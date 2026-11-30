"""Small talk for the Copilot without a language model (approved exception to decision 3).

Only pure social messages are handled here: greetings, "how are you", thanks, goodbye and "what can you do", in
English, Bengali and Banglish (Bengali written in Latin letters). The replies are fixed, friendly sentences with no
water data, no measurements, no predictions and no scientific claims. Any message that carries a real question
(e.g. "Hi, will Rajshahi face a water shortage?") is NOT small talk and goes through the normal AI pipeline.

The matcher is deliberately strict: after removing the recognised social phrases, punctuation and emoji, nothing
may remain except a few filler words. This keeps model calls for real questions and saves quota for greetings.
"""
from __future__ import annotations

import re
import unicodedata
from typing import Literal

Kind = Literal["greeting", "how_are_you", "thanks", "bye", "capabilities"]
Lang = Literal["en", "bn"]

# Bengali script block U+0980-U+09FF
_BN_CHARS = re.compile(r"[ঀ-৿]")

# Phrases per kind. Latin entries cover English and Banglish; longer phrases are matched first.
_PHRASES: dict[Kind, list[str]] = {
    "capabilities": [
        "what can you do", "what can u do", "what do you do", "what are you", "who are you", "what is bluesense",
        "what can bluesense do", "how can you help me", "how can you help", "how can bluesense help me",
        "how can bluesense help", "help me", "help",
        "tumi ki korte paro", "apni ki korte paren", "tumi ke", "apni ke", "ki ki korte paro", "ki ki korte paren",
        "তুমি কী করতে পারো", "তুমি কি করতে পারো", "আপনি কী করতে পারেন", "আপনি কি করতে পারেন", "তুমি কে", "আপনি কে",
        "bluesense কীভাবে আমাকে সাহায্য করতে পারে", "bluesense কী করতে পারে", "bluesense কি করতে পারে",
        "আপনি কীভাবে সাহায্য করতে পারেন", "কীভাবে সাহায্য করতে পারেন", "সাহায্য",
    ],
    "how_are_you": [
        "how are you doing", "how are you", "how r u", "how are u", "how r you", "how is it going", "how's it going",
        "hows it going", "how do you do", "whats up", "what's up", "wassup", "sup",
        "kemon acho", "kemon achen", "kemon aso", "kemon asen", "ki khobor", "ki obostha", "kmn acho", "kmn aso",
        "কেমন আছো", "কেমন আছ", "কেমন আছেন", "কী খবর", "কি খবর", "কি অবস্থা", "কী অবস্থা",
    ],
    "thanks": [
        "thank you so much", "thank you very much", "thanks a lot", "thank you", "thank u", "thanks", "thanx", "thx",
        "ty", "much appreciated", "appreciate it",
        "dhonnobad", "dhonyobad", "dhonnobaad", "onek dhonnobad", "shukriya",
        "অনেক ধন্যবাদ", "ধন্যবাদ", "শুকরিয়া",
    ],
    "bye": [
        "good bye", "goodbye", "bye bye", "bye", "see you later", "see you", "see ya", "take care", "good night",
        "allah hafez", "khoda hafez", "abar dekha hobe", "pore kotha hobe",
        "আল্লাহ হাফেজ", "খোদা হাফেজ", "আবার দেখা হবে", "বিদায়", "শুভ রাত্রি",
    ],
    "greeting": [
        "good morning", "good afternoon", "good evening", "hello there", "hi there", "hey there", "hello", "hiya",
        "hey", "hi", "yo", "greetings",
        "assalamu alaikum", "assalamualaikum", "assalamu alaikum wa rahmatullah", "salam", "salaam", "adab",
        "nomoskar", "namaskar", "suprobhat",
        "আসসালামু আলাইকুম", "আসসালামুয়ালাইকুম", "সালাম", "আদাব", "নমস্কার", "শুভ সকাল", "সুপ্রভাত", "হ্যালো", "হাই",
    ],
}

# Words that may surround the phrases without making the message a question.
_FILLER = {
    "en": {"bluesense", "ai", "bot", "copilot", "assistant", "friend", "buddy", "dear", "sir", "madam", "maam",
           "again", "very", "much", "so", "and", "too", "all", "everyone", "there", "ok", "okay", "great", "nice",
           "cool", "good", "fine", "i", "am", "im", "for", "the", "help", "your", "you", "u", "a", "lot", "oh",
           "well", "please", "now", "then"},
    "bl": {"bhai", "apu", "vai", "bhaiya", "apa", "ji", "jii", "acha", "accha", "thik", "ase", "ache", "achi",
           "ami", "valo", "bhalo", "tomake", "apnake", "o", "to", "re", "na"},
    "bn": {"ভাই", "আপু", "ভাইয়া", "আপা", "জি", "জী", "আচ্ছা", "ঠিক", "আছে", "আমি", "ভালো", "তোমাকে", "আপনাকে",
           "ও", "তো", "রে", "আবারও", "আবার", "আপনার", "তোমার", "জন্য", "সবাইকে", "বন্ধু"},
}
_FILLERS = set().union(*_FILLER.values())

# Words that always mean a real question even inside a social message.
_QUESTION_HINTS = re.compile(
    r"\b(water|rain|rainfall|drought|flood|irrigat\w*|crop\w*|farm\w*|shortage|risk|predict\w*|forecast\w*|"
    r"budget|scenario|weather|temperature|groundwater|river|division|district|rajshahi|dhaka|khulna|sylhet|"
    r"barisal|chittagong|chattogram|rangpur|mymensingh|pani|brishti|sech|fosol|khora|bonna|ekhon|kalke|"
    r"agami|mash|elaka|jela|bibhag)\b|পানি|বৃষ্টি|সেচ|ফসল|খরা|বন্যা|ঝুঁকি|পূর্বাভাস|আবহাওয়া|জেলা|বিভাগ|এলাকা|নদী|"
    r"রাজশাহী|ঢাকা|খুলনা|সিলেট|বরিশাল|চট্টগ্রাম|রংপুর|ময়মনসিংহ|সংকট",
    re.IGNORECASE,
)


def _normalise(text: str) -> str:
    text = unicodedata.normalize("NFC", text).lower().replace("’", "'")
    # drop emoji and symbols, keep letters, digits, Bengali signs, apostrophes and spaces
    out = []
    for ch in text:
        cat = unicodedata.category(ch)
        if ch == "'" or ch.isspace() or cat[0] in ("L", "N", "M"):
            out.append(ch)
        else:
            out.append(" ")
    return re.sub(r"\s+", " ", "".join(out)).strip()


_ORDERED = sorted(((k, _normalise(p)) for k, ps in _PHRASES.items() for p in ps), key=lambda kp: -len(kp[1]))


def classify(message: str) -> Kind | None:
    """The small-talk kind of a message, or None when it contains anything else (then the AI answers)."""
    if len(message) > 120 or _QUESTION_HINTS.search(message):
        return None
    text = f" {_normalise(message)} "
    if not text.strip():
        return None
    found: list[Kind] = []
    for kind, phrase in _ORDERED:
        needle = f" {phrase} "
        while needle in text:
            text = text.replace(needle, " ", 1)
            found.append(kind)
    if not found:
        return None
    rest = [w for w in text.split() if w not in _FILLERS and w != "'"]
    if rest:
        return None
    # priority when several appear ("hi, thanks!"): the most specific intent wins
    for kind in ("capabilities", "how_are_you", "bye", "thanks", "greeting"):
        if kind in found:
            return kind  # type: ignore[return-value]
    return None


def detect_lang(message: str, hint: str | None = None) -> Lang:
    """Bengali script or Banglish -> bn; otherwise the UI language hint, then English."""
    if _BN_CHARS.search(message):
        return "bn"
    words = set(_normalise(message).split())
    if words & {"kemon", "acho", "achen", "aso", "asen", "dhonnobad", "dhonyobad", "dhonnobaad", "khobor",
                "hafez", "nomoskar", "namaskar", "suprobhat", "tumi", "apni", "korte", "paro", "paren", "kmn",
                "obostha", "bhai", "apu", "vai", "bhaiya", "abar", "dekha", "hobe", "adab", "shukriya",
                "assalamu", "alaikum", "assalamualaikum", "salaam", "khoda", "allah"}:
        return "bn"
    if hint == "bn":
        return "bn"
    return "en"


_REPLIES: dict[Lang, dict[Kind, str]] = {
    "en": {
        "greeting": "Hi there! 👋 How can I help you today?",
        "how_are_you": "I'm doing well, thanks for asking! 😊 How are you? Is there anything about water or "
                       "farming I can help with?",
        "thanks": "You're welcome! 😊 Let me know if you have another question.",
        "bye": "Goodbye! 👋 Come back any time you have a question about water or farming.",
        "capabilities": "I can help you understand water in Bangladesh using BlueSense's data: rainfall and "
                        "dryness, water risk and predictions for each division, when to irrigate crops, the "
                        "national water budget and what-if scenarios. Just ask in English, বাংলা or Banglish. "
                        "What would you like to know?",
    },
    "bn": {
        "greeting": "হ্যালো! 👋 আজ আপনাকে কীভাবে সাহায্য করতে পারি?",
        "how_are_you": "আমি ভালো আছি! 😊 আপনি কেমন আছেন?",
        "thanks": "আপনাকেও ধন্যবাদ! 😊 আর কোনো প্রশ্ন থাকলে জানাবেন।",
        "bye": "আল্লাহ হাফেজ! 👋 পানি বা কৃষি নিয়ে প্রশ্ন থাকলে যেকোনো সময় আবার আসবেন।",
        "capabilities": "আমি BlueSense-এর তথ্য দিয়ে বাংলাদেশের পানি সম্পর্কে সহজভাবে বুঝিয়ে বলতে পারি: বৃষ্টি ও "
                        "শুষ্কতা, প্রতিটি বিভাগের পানির ঝুঁকি ও পূর্বাভাস, ফসলে কখন সেচ দেবেন, দেশের পানির হিসাব এবং "
                        "\"কী হলে কী হবে\" পরিস্থিতি। ইংরেজি, বাংলা বা Banglish — যেভাবে সুবিধা, প্রশ্ন করুন। কী "
                        "জানতে চান?",
    },
}


def reply(message: str, lang_hint: str | None = None) -> tuple[Kind, Lang, str] | None:
    """A fixed friendly reply for pure small talk, or None when the message needs the AI pipeline."""
    kind = classify(message)
    if kind is None:
        return None
    lang = detect_lang(message, lang_hint)
    return kind, lang, _REPLIES[lang][kind]
