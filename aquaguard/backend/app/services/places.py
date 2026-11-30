"""District -> division lookup for the Copilot (read-only, deterministic, no model call).

BlueSense has water data for the eight divisions only. When a question names a district, the Copilot is told which
division it belongs to, so the answer can use the division's data and say clearly that it is division-level. The
mapping comes from data/geo/districts.geojson (read, never written). Old and new English spellings, Banglish
spellings and Bengali names are recognised.
"""
from __future__ import annotations

import json
import logging
import re
import unicodedata
from functools import lru_cache

from ..settings import get_settings

log = logging.getLogger(__name__)

DIVISION_NAMES = {"barishal": "Barishal", "chattogram": "Chattogram", "dhaka": "Dhaka", "khulna": "Khulna",
                  "mymensingh": "Mymensingh", "rajshahi": "Rajshahi", "rangpur": "Rangpur", "sylhet": "Sylhet"}

# Extra spellings per GeoJSON district name (official new spellings, common Banglish forms, Bengali script)
_ALIASES: dict[str, list[str]] = {
    "Bagerhat": ["বাগেরহাট"], "Bandarban": ["বান্দরবান"], "Barguna": ["বরগুনা"],
    "Barisal": ["barishal", "বরিশাল"], "Bhola": ["ভোলা"], "Bogra": ["bogura", "বগুড়া", "বগুড়া"],
    "Brahamanbaria": ["brahmanbaria", "b baria", "ব্রাহ্মণবাড়িয়া", "ব্রাহ্মণবাড়িয়া"], "Chandpur": ["চাঁদপুর"],
    "Chittagong": ["chattogram", "ctg", "চট্টগ্রাম"], "Chuadanga": ["চুয়াডাঙ্গা", "চুয়াডাঙ্গা"],
    "Comilla": ["cumilla", "kumilla", "কুমিল্লা"], "Cox's Bazar": ["coxs bazar", "cox bazar", "coxsbazar", "কক্সবাজার"],
    "Dhaka": ["ঢাকা"], "Dinajpur": ["দিনাজপুর"], "Faridpur": ["ফরিদপুর"], "Feni": ["ফেনী"], "Gaibandha": ["গাইবান্ধা"],
    "Gazipur": ["গাজীপুর"], "Gopalganj": ["গোপালগঞ্জ"], "Habiganj": ["হবিগঞ্জ"], "Jamalpur": ["জামালপুর"],
    "Jessore": ["jashore", "যশোর"], "Jhalokati": ["jhalokathi", "jhalakati", "ঝালকাঠি"], "Jhenaidah": ["ঝিনাইদহ"],
    "Joypurhat": ["jaipurhat", "জয়পুরহাট", "জয়পুরহাট"], "Khagrachhari": ["khagrachari", "খাগড়াছড়ি", "খাগড়াছড়ি"],
    "Khulna": ["খুলনা"], "Kishoreganj": ["kishorganj", "কিশোরগঞ্জ"], "Kurigram": ["কুড়িগ্রাম", "কুড়িগ্রাম"],
    "Kushtia": ["কুষ্টিয়া", "কুষ্টিয়া"], "Lakshmipur": ["laxmipur", "lakhsmipur", "লক্ষ্মীপুর"],
    "Lalmonirhat": ["লালমনিরহাট"], "Madaripur": ["মাদারীপুর"], "Magura": ["মাগুরা"], "Manikganj": ["মানিকগঞ্জ"],
    "Maulvibazar": ["moulvibazar", "moulvi bazar", "maulvi bazar", "মৌলভীবাজার"], "Meherpur": ["মেহেরপুর"],
    "Munshiganj": ["মুন্সীগঞ্জ", "মুন্সিগঞ্জ"], "Mymensingh": ["ময়মনসিংহ", "ময়মনসিংহ"],
    "Naogaon": ["নওগাঁ"], "Narail": ["নড়াইল", "নড়াইল"], "Narayanganj": ["নারায়ণগঞ্জ", "নারায়ণগঞ্জ"],
    "Narsingdi": ["narshingdi", "নরসিংদী"], "Natore": ["নাটোর"],
    "Nawabganj": ["chapainawabganj", "chapai nawabganj", "chapai", "চাঁপাইনবাবগঞ্জ"], "Netrakona": ["netrokona", "নেত্রকোনা"],
    "Nilphamari": ["নীলফামারী"], "Noakhali": ["নোয়াখালী", "নোয়াখালী"], "Pabna": ["পাবনা"],
    "Panchagarh": ["পঞ্চগড়", "পঞ্চগড়"], "Patuakhali": ["পটুয়াখালী", "পটুয়াখালী"], "Pirojpur": ["পিরোজপুর"],
    "Rajbari": ["রাজবাড়ী", "রাজবাড়ী"], "Rajshahi": ["রাজশাহী"], "Rangamati": ["রাঙ্গামাটি", "রাঙামাটি"],
    "Rangpur": ["রংপুর"], "Satkhira": ["সাতক্ষীরা"], "Shariatpur": ["শরীয়তপুর", "শরীয়তপুর"], "Sherpur": ["শেরপুর"],
    "Sirajganj": ["সিরাজগঞ্জ"], "Sunamganj": ["সুনামগঞ্জ"], "Sylhet": ["সিলেট"], "Tangail": ["টাঙ্গাইল"],
    "Thakurgaon": ["ঠাকুরগাঁও"],
}


# Bengali and Banglish case endings that may follow a place name (locative, genitive)
_SUFFIX = r"(?:য়|য়|য়ে|এ|ে|তে|র|ের|এর|-এ|-র|-এর|te|ter|er|r|e|y|ye|a)?"


def _norm(text: str) -> str:
    text = unicodedata.normalize("NFC", text).lower().replace("'", "").replace("’", "")
    return re.sub(r"[^\wঀ-৿]+", " ", text).strip()


@lru_cache(maxsize=1)
def _index() -> tuple[tuple[str, str, str], ...]:
    """(normalised alias, district name, division id), longest alias first. Empty when the file is missing."""
    path = get_settings().data_dir / "geo" / "districts.geojson"
    try:
        feats = json.loads(path.read_text(encoding="utf-8"))["features"]
    except (OSError, ValueError, KeyError) as e:
        log.warning("district lookup unavailable: %s", e)
        return ()
    rows: list[tuple[str, str, str]] = []
    for f in feats:
        p = f.get("properties") or {}
        name, div = p.get("name"), p.get("divisionId")
        if not name or div not in DIVISION_NAMES:
            continue
        for alias in [name, *_ALIASES.get(name, [])]:
            rows.append((_norm(alias), name, div))
    rows.sort(key=lambda r: -len(r[0]))
    return tuple(rows)


def districts_in(text: str) -> list[tuple[str, str]]:
    """Districts named in the text as (district, division name), in order of appearance, without duplicates.

    A district that shares its name with its division (Dhaka, Khulna, Rajshahi, ...) is skipped: the user most
    likely means the division, which has data."""
    padded = f" {_norm(text)} "
    hits: list[tuple[int, str, str]] = []
    taken: list[tuple[int, int]] = []
    for alias, name, div in _index():
        # whole word, optionally with a case ending ("বগুড়ায়", "Bogurate", "Naogaoner")
        for m in re.finditer(rf"(?<= ){re.escape(alias)}{_SUFFIX}(?= )", padded):
            start, span = m.start(), (m.start(), m.end())
            if not any(a < span[1] and span[0] < b for a, b in taken):
                taken.append(span)
                if _norm(name) not in {_norm(d) for d in DIVISION_NAMES.values()} and \
                        _norm(name) not in {"barisal", "chittagong"}:
                    hits.append((start, name, DIVISION_NAMES[div]))
    seen: set[str] = set()
    out: list[tuple[str, str]] = []
    for _, name, div in sorted(hits):
        if name not in seen:
            seen.add(name)
            out.append((name, div))
    return out


def context_note(text: str) -> str:
    """App-context note for the model, or "" when no district is named."""
    found = districts_in(text)[:3]
    if not found:
        return ""
    parts = ", ".join(f"{d} is in {v} division" for d, v in found)
    return (f"; districts named by the user: {parts} (BlueSense has division-level data only: use the division and "
            "say the values are for the whole division)")
