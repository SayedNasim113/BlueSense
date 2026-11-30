"""Optional `lang=bn` for API text (Stage B): backward compatible, presentation only, data untouched."""
from __future__ import annotations

import hashlib
import re

import pytest

from app.i18n import SKIP_KEYS, TEXT_KEYS, localize, translate
from app.settings import get_settings

BN = re.compile(r"[ঀ-৿]")
GETS = ["/api/overview?region=bd", "/api/alerts?region=bd", "/api/predictions/scarcity?region=sylhet&horizon=1",
        "/api/predictions/demand?region=bd", "/api/predictions/groundwater?region=bd", "/api/budget?region=bd",
        "/api/map/layers?region=bd", "/api/dashboard/summary?region=rangpur", "/api/explorer/intelligence?region=dhaka",
        "/api/explorer/overview", "/api/explorer/compare?region=bd&a=1991-2000&b=2016-2025",
        "/api/water/scarcity/divisions", "/api/weather/current?region=bd", "/api/groundwater/trends?region=bd",
        "/api/models/metrics", "/api/regions", "/api/health"]
POSTS = [("/api/irrigation/estimate", {"crop": "potato", "region": "rangpur", "soil": "sandy_loam", "areaHa": 1.5,
                                       "plantingDate": "2026-11-15"}),
         ("/api/whatif", {"region": "bd", "params": {"rainfallChangePct": -20}}), ("/api/flow/simulate", {}),
         ("/api/budget/optimize", {"region": "bd"})]


def _with(url: str, lang: str) -> str:
    return f"{url}{'&' if '?' in url else '?'}lang={lang}"


def _same_except_text(a, b, key=None, path="$"):
    """b equals a except string values of text fields (which may differ); returns the list of differences."""
    if isinstance(a, dict):
        if not isinstance(b, dict) or a.keys() != b.keys():
            return [f"{path}: keys differ"]
        return [d for k in a for d in _same_except_text(a[k], b[k], k if key not in SKIP_KEYS else "_skip", f"{path}.{k}")]
    if isinstance(a, list):
        if not isinstance(b, list) or len(a) != len(b):
            return [f"{path}: list length differs"]
        return [d for i, (x, y) in enumerate(zip(a, b, strict=True)) for d in _same_except_text(x, y, key, f"{path}[{i}]")]
    if isinstance(a, str) and key in TEXT_KEYS:
        return []
    return [] if a == b and type(a) is type(b) else [f"{path}: {a!r} != {b!r}"]


def _strings(o, key=None):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from _strings(v, k)
    elif isinstance(o, list):
        for v in o:
            yield from _strings(v, key)
    elif isinstance(o, str):
        yield key, o


@pytest.mark.parametrize("url", GETS)
def test_without_lang_or_with_en_the_response_is_unchanged(client, url):
    plain = client.get(url)
    assert plain.status_code == 200, plain.text
    for lang in ("en", "fr"):  # an unknown language is ignored, never an error
        r = client.get(_with(url, lang))
        assert r.status_code == 200 and r.json() == plain.json()
        assert "content-language" not in r.headers


@pytest.mark.parametrize("url", GETS)
def test_bengali_changes_only_text_never_numbers_ids_or_structure(client, url):
    en = client.get(url).json()
    r = client.get(_with(url, "bn"))
    assert r.status_code == 200 and r.headers["content-language"] == "bn"
    assert _same_except_text(en, r.json()) == []


@pytest.mark.parametrize("url,body", POSTS)
def test_bengali_post_responses_keep_all_values(client, url, body):
    en = client.post(url, json=body)
    bn = client.post(_with(url, "bn"), json=body)
    assert en.status_code == bn.status_code == 200, bn.text
    assert _same_except_text(en.json(), bn.json()) == []


def test_key_content_is_in_bengali(client):
    def bengali_share(payload, keys):
        texts = [s for k, s in _strings(payload) if k in keys and re.search(r"[A-Za-z]{3}", s) or (k in keys and BN.search(s))]
        return sum(1 for s in texts if BN.search(s)) / max(len(texts), 1), texts

    checks = [
        (client.get("/api/dashboard/summary?region=rangpur&lang=bn").json()["data"]["insights"], {"text"}),
        (client.get("/api/explorer/intelligence?region=dhaka&lang=bn").json()["data"],
         {"text", "summary", "limitations", "suggestions"}),
        (client.get("/api/alerts?region=bd&lang=bn").json(), {"message", "title", "recommendation"}),
        (client.get("/api/predictions/scarcity?region=sylhet&horizon=1&lang=bn").json(), {"summary", "limitations"}),
        (client.post("/api/irrigation/estimate?lang=bn", json=POSTS[0][1]).json(), {"recommendations", "note"}),
        (client.get("/api/budget?region=bd&lang=bn").json(), {"notes", "periodLabel"}),
        (client.post("/api/flow/simulate?lang=bn", json={}).json(), {"disclaimer"}),
    ]
    for payload, keys in checks:
        share, texts = bengali_share(payload, keys)
        assert texts and share >= 0.9, (keys, [t for t in texts if not BN.search(t)])


def test_error_messages_are_translated_and_codes_kept(client):
    en = client.post("/api/irrigation/estimate", json={"crop": "nope"})
    bn = client.post("/api/irrigation/estimate?lang=bn", json={"crop": "nope"})
    assert en.status_code == bn.status_code == 422
    assert bn.json()["code"] == en.json()["code"] and BN.search(bn.json()["detail"]) and "'nope'" in bn.json()["detail"]
    r = client.get("/api/overview?region=atlantis&lang=bn")
    assert r.status_code == 404 and r.json()["code"] == client.get("/api/overview?region=atlantis").json()["code"]
    assert "'atlantis'" in r.json()["detail"] and BN.search(r.json()["detail"])


def test_numbers_and_dates_inside_sentences_are_copied_exactly():
    en = ("Rainfall in the 30 days to 2026-11-13 was 55% below the 1991–2020 mean in Rangpur — 'Deficient' "
          "(IMD categories).")
    bn = translate(en)
    assert BN.search(bn) and "2026-11-13" in bn and "55%" in bn and "রংপুর" in bn
    s = "Annual rainfall decreased by about 121 mm per decade over 1991–2025 (95% interval -233 to -10)."
    assert all(x in translate(s) for x in ("121", "1991–2025", "-233", "-10"))


def test_unknown_text_stays_english_and_identifiers_are_never_translated():
    assert translate("A sentence BlueSense has no template for.") == "A sentence BlueSense has no template for."
    obj = {"id": "High", "code": "Low", "unit": "mm", "status": "fresh", "name": "Dhaka", "label": "High",
           "value": 3.5, "meta": {"attribution": ["Rainfall"], "note": "Not a groundwater level"}}
    out = localize(obj, "bn")
    assert out["id"] == "High" and out["code"] == "Low" and out["unit"] == "mm" and out["name"] == "Dhaka"
    assert out["label"] == "উচ্চ" and out["value"] == 3.5 and out["meta"]["attribution"] == ["Rainfall"]
    assert out["meta"]["note"] == "ভূগর্ভস্থ পানির স্তর নয়"
    assert obj["label"] == "High"  # input not modified
    assert localize(obj, "en") is obj and localize(obj, None) is obj


def test_copilot_stream_is_not_rewritten_by_the_language_layer(client):
    r = client.post("/api/copilot/stream?lang=bn", json={"message": "Hi"})
    assert r.status_code == 200 and r.headers["content-type"].startswith("text/event-stream")
    assert "content-language" not in r.headers and '"type": "delta"' in r.text


def test_the_language_layer_never_writes_to_the_database(client):
    """GETs and the read-only POSTs leave the (test-copy) database byte-identical with lang=bn. POST /api/whatif
    already logs each run in its `scenarios` table (existing behaviour); it stores the English summary either way."""
    path = get_settings().db_path
    before = hashlib.sha256(path.read_bytes()).hexdigest()
    for url in GETS:
        client.get(_with(url, "bn"))
    for url, body in POSTS:
        if url != "/api/whatif":
            client.post(_with(url, "bn"), json=body)
    assert hashlib.sha256(path.read_bytes()).hexdigest() == before

    import sqlite3
    client.post(_with("/api/whatif", "bn"), json={"region": "bd", "params": {"rainfallChangePct": -11}})
    con = sqlite3.connect(path)
    try:
        stored = con.execute("SELECT summary_json FROM scenarios ORDER BY rowid DESC LIMIT 1").fetchone()[0]
    finally:
        con.close()
    assert not BN.search(stored)  # stored records stay English; only the response is translated
