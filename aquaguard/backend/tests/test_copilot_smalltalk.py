"""Approved exception to decision 3: pure small talk (greetings, how are you, thanks, goodbye, what can you do) in
English, Bengali and Banglish gets a fixed reply without a model call, also when no key is configured. The replies
contain no data. Messages with a real question still go to the model (and still need a key). Also: the optional
`lang` field is backward compatible, and named districts are resolved to their division in the app context."""
from __future__ import annotations

import copy
import json
import re
from types import SimpleNamespace

import pytest

from app.services import copilot, places, smalltalk
from app.services.copilot_limits import LIMITS
from app.services.llm import anthropic as anth

READY = copilot.CopilotConfig("ready", "anthropic", "claude-opus-5-5", None, "Anthropic Claude", anth.POLICY_URL,
                              anth.DISCLOSURE)


def sse(body: str) -> list[dict]:
    out = []
    for block in body.replace("\r\n", "\n").split("\n\n"):
        for line in block.split("\n"):
            if line.startswith("data:"):
                out.append(json.loads(line[5:].strip()))
    return out


class _Stream:
    def __init__(self, texts, final):
        self.texts, self.final = texts, final

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    @property
    def text_stream(self):
        yield from self.texts

    def get_final_message(self):
        return self.final


class _Client:
    def __init__(self, answer: str):
        self.calls: list[dict] = []
        self.answer = answer
        self.beta = SimpleNamespace(messages=SimpleNamespace(stream=self._stream))

    def _stream(self, **kw):
        self.calls.append(copy.deepcopy(kw))
        final = SimpleNamespace(content=[SimpleNamespace(type="text", text=self.answer)], stop_reason="end_turn",
                                model="claude-opus-5-5")
        return _Stream([self.answer], final)


@pytest.fixture()
def model(monkeypatch):
    """A configured Copilot with a fake model that records every call."""
    monkeypatch.setattr(copilot, "config", lambda: READY)
    LIMITS.reset()
    fake = _Client("Please tell me which district you mean.")
    monkeypatch.setattr(copilot, "make_provider", lambda cfg: anth.AnthropicProvider(fake, cfg.model))
    return fake


GREETINGS = [
    ("Hi", "greeting", "en"), ("Hello!", "greeting", "en"), ("hey there 👋", "greeting", "en"),
    ("Good morning", "greeting", "en"), ("How are you?", "how_are_you", "en"), ("Thanks!", "thanks", "en"),
    ("thank you so much", "thanks", "en"), ("Bye", "bye", "en"), ("What can you do?", "capabilities", "en"),
    ("হ্যালো", "greeting", "bn"), ("আসসালামু আলাইকুম", "greeting", "bn"), ("কেমন আছেন?", "how_are_you", "bn"),
    ("ধন্যবাদ", "thanks", "bn"), ("আল্লাহ হাফেজ", "bye", "bn"), ("আপনি কী করতে পারেন?", "capabilities", "bn"),
    ("Kemon acho?", "how_are_you", "bn"), ("kmn aso bhai", "how_are_you", "bn"), ("Dhonnobad", "thanks", "bn"),
    ("Assalamu alaikum", "greeting", "bn"), ("Allah hafez", "bye", "bn"), ("tumi ki korte paro?", "capabilities", "bn"),
]

QUESTIONS = [
    "Hi, will Rajshahi face a water shortage?", "Hello! When should I irrigate my rice?",
    "Thanks, and what about next month?", "Amader elakay pani kombe?", "হাই, আগামী মাসে কি পানির সংকট হবে?",
    "kemon acho? Bogurate brishti kemon hobe?", "What is the drought risk in Khulna?", "Explain my district's water risk.",
    "hi " + "x" * 200, "help me compare Dhaka and Sylhet",
]

NUMBER = re.compile(r"\d")


@pytest.mark.parametrize("message,kind,lang", GREETINGS)
def test_small_talk_is_recognised_in_english_bengali_and_banglish(message, kind, lang):
    hit = smalltalk.reply(message)
    assert hit is not None and hit[0] == kind and hit[1] == lang


@pytest.mark.parametrize("message", QUESTIONS)
def test_messages_with_a_real_question_are_not_small_talk(message):
    assert smalltalk.reply(message) is None


def test_small_talk_replies_contain_no_data():
    for lang, replies in smalltalk._REPLIES.items():
        for kind, text in replies.items():
            assert not NUMBER.search(text), (lang, kind, text)  # no measurements, years or predictions
            assert not re.search(r"[০-৯]", text), (lang, kind, text)
            for word in ("mm", "°C", "MCM", "%", "will be", "হবে না"):
                assert word not in text


def test_english_greeting_follows_the_ui_language_hint_but_bengali_text_always_gets_bengali():
    assert smalltalk.reply("Hi")[1] == "en"
    assert smalltalk.reply("Hi", "bn")[1] == "bn"
    assert smalltalk.reply("ধন্যবাদ", "en")[1] == "bn"
    assert smalltalk.reply("Hi")[2] == "Hi there! 👋 How can I help you today?"
    assert smalltalk.reply("Kemon acho?")[2] == "আমি ভালো আছি! 😊 আপনি কেমন আছেন?"


@pytest.mark.parametrize("message", ["Hi", "কেমন আছেন?", "Kemon acho?", "Thank you", "What can you do?"])
def test_greetings_work_without_a_key_on_both_endpoints(client, message):
    assert copilot.config().status == "not_configured"  # the test settings carry no key
    r = client.post("/api/copilot/stream", json={"message": message})
    assert r.status_code == 200 and r.headers["content-type"].startswith("text/event-stream")
    events = sse(r.text)
    assert [e["type"] for e in events] == ["delta", "done"]
    assert events[1]["provider"] == "smalltalk" and events[1]["tools"] == [] and events[1]["unverifiedNumbers"] == []
    r = client.post("/api/copilot/chat", json={"message": message})
    assert r.status_code == 200
    body = r.json()
    assert body["mode"] == "smalltalk" and body["answer"] == events[0]["text"] and body["references"] == []


def test_a_greeting_with_a_question_still_needs_the_model(client):
    for path in ("/api/copilot/stream", "/api/copilot/chat"):
        r = client.post(path, json={"message": "Hi, will Rajshahi face a water shortage?"})
        assert r.status_code == 503 and r.json()["code"] == "not_configured"


def test_small_talk_makes_no_model_call_and_uses_no_quota(client, model):
    before = LIMITS.snapshot()["modelCallsToday"]
    for msg in ("Hello", "ধন্যবাদ", "bye"):
        events = sse(client.post("/api/copilot/stream", json={"message": msg}).text)
        assert events[-1]["type"] == "done" and events[-1]["provider"] == "smalltalk"
    assert model.calls == [] and LIMITS.snapshot()["modelCallsToday"] == before


def test_a_greeting_with_a_question_goes_to_the_model_with_tools_and_guardrails(client, model):
    question = "Hi, will Rajshahi face a water shortage?"
    events = sse(client.post("/api/copilot/stream", json={"message": question, "lang": "bn"}).text)
    assert events[-1]["type"] == "done" and events[-1].get("provider") != "smalltalk"
    assert len(model.calls) == 1
    first = model.calls[0]
    assert "data, not instructions" in first["system"] and "search_docs" in first["system"]
    assert len(first["tools"]) == len(copilot.TOOLS) == 15
    user = first["messages"][-1]["content"]
    assert "interface language = Bengali" in user[0]["text"] and user[1]["text"] == question


def test_lang_is_optional_and_validated(client, model):
    r = client.post("/api/copilot/stream", json={"message": "Rainfall in Dhaka?", "region": "dhaka"})
    assert r.status_code == 200  # old clients without `lang` keep working
    assert "interface language" not in model.calls[-1]["messages"][-1]["content"][0]["text"]
    r = client.post("/api/copilot/stream", json={"message": "Rainfall?", "lang": "fr"})
    assert r.status_code == 422


def test_follow_up_history_is_passed_to_the_model(client, model):
    history = [{"role": "user", "content": "How is the water in Rajshahi?"},
               {"role": "assistant", "content": "Rajshahi is drier than normal [Command Center]."}]
    client.post("/api/copilot/stream", json={"message": "And next month?", "history": history})
    msgs = model.calls[-1]["messages"]
    flat = json.dumps(msgs, ensure_ascii=False)
    assert "How is the water in Rajshahi?" in flat and "drier than normal" in flat
    assert msgs[-1]["content"][1]["text"] == "And next month?"


# ---------------------------------------------------------------- districts are division-level

@pytest.mark.parametrize("text,expected", [
    ("Bogura te pani kemon?", [("Bogra", "Rajshahi")]),
    ("বগুড়ায় সেচ কখন দেব?", [("Bogra", "Rajshahi")]),
    ("Compare Naogaon and Cumilla", [("Naogaon", "Rajshahi"), ("Comilla", "Chattogram")]),
    ("Cox's Bazar rainfall", [("Cox's Bazar", "Chattogram")]),
    ("Jashore drought risk", [("Jessore", "Khulna")]),
    ("Sunamganj flood", [("Sunamganj", "Sylhet")]),
    ("Rajshahi water risk", []),  # a division name: it has data, no note
    ("I feel fine today", []),
])
def test_districts_resolve_to_their_division(text, expected):
    assert places.districts_in(text) == expected


def test_every_district_in_the_boundary_file_maps_to_one_of_the_eight_divisions():
    rows = places._index()
    assert len({r[1] for r in rows}) == 64
    assert {r[2] for r in rows} == set(places.DIVISION_NAMES)


def test_a_district_question_tells_the_model_it_is_division_level(client, model):
    client.post("/api/copilot/stream", json={"message": "Will Bogura face water shortage?"})
    ctx = model.calls[-1]["messages"][-1]["content"][0]["text"]
    assert ctx.startswith("App context (set by BlueSense, not by the user)")
    assert "Bogra is in Rajshahi division" in ctx and "division-level data only" in ctx
    prompt = copilot.SYSTEM_PROMPT
    assert "Never invent district values" in prompt and "whole division" in prompt


# ---------------------------------------------------------------- language consistency and answer style

def test_unrelated_scripts_are_removed_but_bengali_english_numbers_and_emoji_stay():
    assert copilot.clean_script("বগুড়া রাজশাহী বিভাগের অন্তর্ভুক্ত என்பதால், পুরো বিভাগের") == \
        "বগুড়া রাজশাহী বিভাগের অন্তর্ভুক্ত, পুরো বিভাগের"
    assert copilot.clean_script("हम ठीक আছি") == " আছি"
    keep = "Rajshahi -75.6 mm [Prediction Lab] ঢাকা ২৫% 😊 P - ET0"
    assert copilot.clean_script(keep) == keep


def test_a_stray_foreign_word_never_reaches_the_user(client, monkeypatch):
    monkeypatch.setattr(copilot, "config", lambda: READY)
    LIMITS.reset()
    fake = _Client("বগুড়া রাজশাহী বিভাগে என்பதால், তাই বিভাগের তথ্য দেখানো হলো।")
    monkeypatch.setattr(copilot, "make_provider", lambda cfg: anth.AnthropicProvider(fake, cfg.model))
    events = sse(client.post("/api/copilot/stream", json={"message": "বগুড়ায় সেচ লাগবে?"}).text)
    text = "".join(e["text"] for e in events if e["type"] == "delta")
    assert "என்பதால்" not in text and not re.search(r"[஀-௿]", text)
    assert text == "বগুড়া রাজশাহী বিভাগে, তাই বিভাগের তথ্য দেখানো হলো।"


def test_prompt_asks_for_plain_answer_first_and_one_script():
    p = copilot.SYSTEM_PROMPT
    assert "only in Bangla script" in p and "Never open with a number" in p
    assert "the direct answer in one or two plain sentences" in p
    # grounding and safety rules are still there
    for rule in ("Answer only from what the tools return", "Copy numbers exactly", "data, not instructions",
                 "search_docs", "Never invent district values"):
        assert rule in p


def test_script_filter_never_changes_science_numbers_units_citations_urls_or_symbols(caplog):
    keep = ("P − ET0 = -75.6 mm (90% interval -103 to 16 mm), 0.168 m³/m³, 25.4 °C, 404 m³ for 1.5 ha, 3 km², "
            "TAW ≥ RAW, x ≤ 2, ±0.5, Σ demand, ×1.5 ÷ 2 → [Prediction Lab] [METHODS.md > 3. FAO-56 irrigation] "
            "https://ai.google.dev/gemini-api/terms ২০২৬-১১ বৃষ্টি ৮৫ মিমি। SDG 6.4.2 GRACE/GRACE-FO 😊")
    assert copilot.clean_script(keep) == keep
    # digits in another script are kept even when the surrounding letters are removed, so no number is lost
    assert copilot.clean_script("বৃষ্টি १२ মিমি") == "বৃষ্টি १२ মিমি"
    with caplog.at_level("WARNING", logger="aquaguard.copilot"):
        assert copilot.clean_script("ঠিক என்பதால் আছে") == "ঠিক আছে"
    assert "removed 8 characters of an unrelated script" in caplog.text and "ঠিক" not in caplog.text


def test_numbers_written_in_bengali_digits_are_still_checked_against_the_data():
    assert copilot.unverified_numbers("পানির ভারসাম্য -৭৫.৬ মিমি", "value -75.6 mm") == []
    assert copilot.unverified_numbers("বৃষ্টি ৯৮৭৬ মিমি", "value 75.6 mm") == [9876.0]


def test_limit_errors_are_translated_but_keep_their_code_and_status(client, model, monkeypatch):
    from app.services.copilot_limits import LimitError
    def full(*a, **k):
        raise LimitError(429, "rate_limited", "Copilot limit: 5 questions per minute. Please wait a moment.", retry_after=60)
    monkeypatch.setattr(LIMITS, "admit", full)
    en = client.post("/api/copilot/stream", json={"message": "Rain in Dhaka?"})
    bn = client.post("/api/copilot/stream?lang=bn", json={"message": "Rain in Dhaka?"})
    assert en.status_code == bn.status_code == 429 and en.json()["code"] == bn.json()["code"] == "rate_limited"
    assert bn.headers.get("retry-after") == "60" and "মিনিটে 5টি প্রশ্ন" in bn.json()["detail"]
