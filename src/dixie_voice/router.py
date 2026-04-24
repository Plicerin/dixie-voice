from dataclasses import dataclass
import re


@dataclass
class Intent:
    name: str
    payload: str


# Patterns are tried in order. First match wins.
# Each entry: (intent_name, compiled regex). The first capture group becomes the payload.
_PATTERNS = [
    ("note",        re.compile(r"^(?:take down (?:this )?note(?: about [^:]*)?:?\s*)(.+)$", re.I)),
    ("ingest",      re.compile(r"^(?:ingest (?:this|that)?\s*:?\s*)(.+)$", re.I)),
    ("query",       re.compile(r"^(?:query|what do (?:we|you) know about)\s+(.+)$", re.I)),
    ("reminder",    re.compile(r"^(?:remind me to)\s+(.+)$", re.I)),
    ("open",        re.compile(r"^(?:open)\s+(.+)$", re.I)),
    ("status",      re.compile(r"^(?:status)\s*$", re.I)),
    ("idea",        re.compile(r"^(?:new idea(?: for (?:games?|apps?|songs?))?)\s*:?\s*(.+)$", re.I)),
]


def strip_wake_word(utterance: str, wake: str = "dixie") -> str:
    pat = re.compile(rf"^\s*(?:hey\s+)?{re.escape(wake)}[\s,]+", re.I)
    return pat.sub("", utterance.strip())


def route(utterance: str, wake_word: str = "dixie") -> Intent:
    body = strip_wake_word(utterance, wake_word)
    for name, pat in _PATTERNS:
        m = pat.match(body)
        if m:
            payload = m.group(1).strip() if m.groups() else ""
            return Intent(name=name, payload=payload)
    return Intent(name="passthrough", payload=body)
