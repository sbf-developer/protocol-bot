"""Semantic intent layer — keyword/topic matching when strict rules miss.

This is Phase A of the hybrid stack. Phase B can replace/augment this with
a trained llm-viz mapper; the protocol layer stays the same.
"""

from __future__ import annotations

import re

from autist_bot.protocol import Intent, ParsedMessage, Register

# Topic → keywords (order matters: first match wins)
CAPABILITY_TOPICS: list[tuple[str, list[str]]] = [
    ("code", [
        r"\bcode\b", r"\bcod(?:e|ing)\b", r"\bprogram", r"\bpython\b", r"\bjavascript\b",
        r"\bscript", r"\bsoftware\b", r"\bdevelop", r"\bdebug\b", r"\bcompile\b",
        r"\bbuild\s+(?:an?\s+)?app", r"\bwrite\s+(?:a\s+)?program",
    ]),
    ("internet", [
        r"\binternet\b", r"\bweb\b", r"\bsearch\b", r"\bgoogle\b", r"\bonline\b",
        r"\bbrowse\b", r"\blook\s+up\b",
    ]),
    ("remember", [
        r"\bremember\b", r"\brecall\b", r"\bmemor", r"\bforget\b",
        r"\bkeep\s+in\s+mind\b",
    ]),
    ("learn", [
        r"\blearn\b", r"\btrain\b", r"\bteach\s+yourself\b", r"\bsmarter\b",
        r"\bimprove\b", r"\bevolve\b",
    ]),
    ("feel", [
        r"\bfeel\b", r"\bemotion", r"\bconscious", r"\balive\b", r"\bsentient\b",
        r"\bself[\-\s]?aware\b", r"\bsoul\b",
    ]),
    ("see", [r"\bsee\b", r"\bvision\b", r"\bimage\b", r"\bpicture\b", r"\blook\s+at\b"]),
    ("hear", [r"\bhear\b", r"\blisten\b", r"\bvoice\b", r"\bspeak\b", r"\btalk\b"]),
    ("draw", [r"\bdraw\b", r"\bpaint\b", r"\bart\b", r"\billustrat"]),
    ("translate", [r"\btranslat", r"\blanguage\b", r"\bspeak\s+french\b", r"\bspeak\s+spanish\b"]),
]

CAN_YOU_PATTERNS = [
    r"\b(can|could|would|will|do|does|are|is)\s+(?:you|u|autist\s+bot)\b",
    r"\b(can|could)\s+(?:you|u)\b",
    r"\bare\s+(?:you|u)\s+able\b",
    r"\bdo\s+(?:you|u)\s+know\s+how\b",
    r"\b(?:you|u)\s+(?:able|capable)\b",
]

BOT_STATUS_PATTERNS = [
    r"\bwhat\s+(?:are|re|r)\s+(?:you|u)\s+doing\b",
    r"\bwhat(?:'?s|\s+is)\s+(?:you|u|up)\s+(?:doing|up\s+to)\b",
    r"\bwhat\s+(?:are|re)\s+(?:you|u)\s+up\s+to\b",
    r"\bwhatcha\s+doin\b",
    r"\bwhat\s+do\s+(?:you|u)\s+do\s+(?:all\s+day|right\s+now)\b",
]

WHY_PATTERNS = [
    r"^why\??$",
    r"\bwhy\s+(?:did|do|does|is|are|can|would)\b",
    r"\bhow\s+come\b",
]


def _matches(text: str, patterns: list[str]) -> bool:
    lower = text.lower()
    return any(re.search(p, lower) for p in patterns)


def _detect_topic(text: str) -> str | None:
    lower = text.lower()
    for topic, patterns in CAPABILITY_TOPICS:
        if any(re.search(p, lower) for p in patterns):
            return topic
    return None


def _extract_query_word(text: str) -> str | None:
    """Best-effort keyword from unknown message for repair."""
    lower = text.lower()
    stop = {
        "a", "an", "the", "is", "are", "can", "you", "u", "do", "does", "what",
        "how", "why", "when", "where", "please", "could", "would", "will", "me",
        "my", "to", "for", "of", "in", "on", "at", "it", "that", "this", "be",
    }
    words = re.findall(r"[a-z']+", lower)
    for w in words:
        if w not in stop and len(w) > 2:
            return w
    return None


def semantic_parse(text: str, register: Register = Register.NEUTRAL) -> ParsedMessage | None:
    """Try to infer intent from meaning when strict rules fail."""
    lower = text.lower().strip()

    if _matches(text, BOT_STATUS_PATTERNS):
        return ParsedMessage(
            intent=Intent.BOT_STATUS,
            register=register,
            raw=text,
            confidence=0.85,
        )

    if _matches(text, CAN_YOU_PATTERNS) or re.match(
        r"^(can|do|are)\s+(?:you|u)\s+\w+", lower
    ):
        topic = _detect_topic(text) or "general"
        return ParsedMessage(
            intent=Intent.ASK_CAPABILITY,
            slots={"topic": topic},
            register=register,
            raw=text,
            confidence=0.8 if topic != "general" else 0.65,
        )

    # Bare topic question: "python?" / "coding"
    topic = _detect_topic(text)
    if topic and len(lower.split()) <= 4:
        return ParsedMessage(
            intent=Intent.ASK_CAPABILITY,
            slots={"topic": topic},
            register=register,
            raw=text,
            confidence=0.6,
        )

    if _matches(text, WHY_PATTERNS):
        return ParsedMessage(
            intent=Intent.REPAIR,
            slots={"kind": "why", "query": text.strip()},
            register=register,
            raw=text,
            confidence=0.7,
        )

    # Partial topic in otherwise unknown message → repair with hint
    topic = _detect_topic(text)
    if topic:
        return ParsedMessage(
            intent=Intent.REPAIR,
            slots={"kind": "topic_hint", "topic": topic, "query": text.strip()},
            register=register,
            raw=text,
            confidence=0.55,
        )

    query = _extract_query_word(text)
    if query:
        return ParsedMessage(
            intent=Intent.REPAIR,
            slots={"kind": "unknown", "query": query, "raw_query": text.strip()},
            register=register,
            raw=text,
            confidence=0.4,
        )

    return None
