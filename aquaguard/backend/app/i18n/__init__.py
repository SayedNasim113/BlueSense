"""Presentation-layer localisation of API text (optional, backward compatible).

When a request carries ``lang=bn``, the JSON response is passed through :func:`localize`: the string values of known
text fields (messages, notes, insights, findings, recommendations, disclaimers, labels, error details) are replaced
with deterministic Bengali templates. Nothing else changes: numbers, ids, codes, units, sources, licences, dates and
every non-text field stay byte-for-byte identical, the database and stored records stay English, and no language model
is used. A sentence without a template stays in English (safe fallback). Without ``lang`` (or with ``lang=en``)
responses are exactly as before.
"""
from __future__ import annotations

import re
from functools import lru_cache
from typing import Any

from .bn import EXACT, NAMES, TEMPLATES, TERMS

SUPPORTED = ("en", "bn")

# Fields whose string values are human-readable text. Keys not listed here are never changed.
TEXT_KEYS = frozenset({
    "message", "recommendation", "recommendations", "title", "scopeNote", "note", "notes", "periodLabel", "text",
    "comparisonLabel", "label", "topic", "limitations", "suggestions", "summary", "disclaimer", "startBasis",
    "description", "detail", "period", "window", "layer", "spatial", "temporal", "aggregation", "resolutionNote",
    "classSource", "drynessClass", "stressClass", "value", "context", "reason", "explanation",
})
# Containers whose subtree is data, not presentation text (never translated even if a key matches)
SKIP_KEYS = frozenset({"attribution", "licence", "license", "sources", "sourceIds", "source", "sourceId", "id",
                       "code", "key", "unit", "units", "region", "regionId", "kind", "status", "dataKind", "provenance",
                       "href", "formula", "rule", "basis", "thresholdSource", "classes", "tools", "input", "name",
                       "nameBn", "timezone", "observedAt", "retrievedAt", "asOf", "t", "month", "targetMonth"})

_SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9'(])")


# typed placeholders: {x:n} number, {x:v} number with optional %, {x:d} date or month, {x:w} one word
_TYPES = {"n": r"[-+−]?\d[\d,]*(?:\.\d+)?", "v": r"[-+−]?\d[\d,]*(?:\.\d+)?\s?%?",
          "d": r"\d{4}-\d{2}(?:-\d{2})?|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{4}", "w": r"[A-Za-z][A-Za-z-]*",
          # risk / stress levels and dryness, rainfall and FAO classes
          "r": r"Extremely high|Medium-high|Low-medium|Critical|High|Medium|Low|No stress",
          "c": r"Extremely dry|Severely dry|Moderately dry|Near normal or wet|Moderately wet|Very wet|Extremely wet|"
               r"Large deficient|Deficient|Normal|Large excess|Excess|No rain|No stress|Low|Medium|High|Critical|"
               r"not classified|class unavailable|no class"}
_ANY = r"(?:(?!\.\s+[A-Z]).)+?"


def _compile(pattern: str) -> re.Pattern[str]:
    out, pos = [], 0
    for m in re.finditer(r"\{(\w+)(?::(\w))?\}", pattern):
        out.append(re.escape(pattern[pos:m.start()]))
        # an untyped value never spans a sentence boundary (". " followed by a capital)
        out.append(f"(?P<{m.group(1)}>{_TYPES[m.group(2)] if m.group(2) else _ANY})")
        pos = m.end()
    out.append(re.escape(pattern[pos:]))
    return re.compile("^" + "".join(out) + "$", re.S)


_COMPILED = [(_compile(en), re.sub(r"\{(\w+):\w\}", r"{\1}", bn)) for en, bn in TEMPLATES]
_MONTH = re.compile(r"^(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) (\d{4})$")


def term(value: str) -> str:
    """A captured value: place names, class words and month labels are translated; numbers and dates stay."""
    v = value.strip()
    if v in NAMES:
        return NAMES[v]
    if v in TERMS:
        return TERMS[v]
    if v in EXACT:
        return EXACT[v]
    m = _MONTH.match(v)
    if m:
        return f"{TERMS[m.group(1)]} {m.group(2)}"
    if v.endswith(" Division") and v[:-9] in NAMES:
        return f"{NAMES[v[:-9]]} বিভাগ"
    return value


def _value(v: str) -> str:
    """A captured value: a known term, a comma-separated list of terms, or any translatable text."""
    t = term(v)
    if t != v:
        return t
    if ", " in v:
        return ", ".join(_value(x) for x in v.split(", "))
    return translate(v)


def _one(text: str) -> str | None:
    hit = EXACT.get(text)
    if hit is not None:
        return hit
    for rx, bn in _COMPILED:
        m = rx.match(text)
        if m:
            return bn.format(**{k: _value(v) for k, v in m.groupdict().items()})
    t = term(text)
    return t if t != text else None


@lru_cache(maxsize=4096)
def translate(text: str) -> str:
    """Bengali for one API text; unknown sentences stay English."""
    if not text or not re.search(r"[A-Za-z]{2}", text):
        return text
    whole = _one(text)
    if whole is not None:
        return whole
    for splitter, joiner in ((_SENTENCE, " "), (re.compile(r";\s+"), "; ")):
        parts = splitter.split(text)
        if len(parts) > 1:
            done = [translate(p) for p in parts]
            if any(d != p for d, p in zip(done, parts, strict=True)):
                return joiner.join(done)
    return text


def localize(obj: Any, lang: str | None, key: str | None = None) -> Any:
    """A copy of a decoded JSON body with text fields in ``lang``; ``obj`` itself is not modified."""
    if lang != "bn":
        return obj
    if isinstance(obj, dict):
        return {k: (v if k in SKIP_KEYS else localize(v, lang, k)) for k, v in obj.items()}
    if isinstance(obj, list):
        return [localize(v, lang, key) for v in obj]
    if isinstance(obj, str) and key in TEXT_KEYS:
        return translate(obj)
    return obj
