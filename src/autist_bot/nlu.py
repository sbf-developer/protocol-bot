"""Hybrid NLU — rules first, semantic layer second, neural mapper optional (Phase B)."""

from __future__ import annotations

from autist_bot.parser import parse_message as rule_parse
from autist_bot.protocol import Intent, ParsedMessage
from autist_bot.semantic import semantic_parse
from autist_bot.session import SessionState


def parse_hybrid(text: str, session: SessionState | None = None) -> ParsedMessage:
    """
    Parse user text using layered NLU:
    1. Strict rule parser (fast, exact)
    2. Semantic keyword layer (fuzzy, capability/status/repair)
    3. Future: neural mapper if checkpoint loaded
    """
    result = rule_parse(text)

    if result.intent != Intent.UNKNOWN:
        return result

    semantic = semantic_parse(text, register=result.register)
    if semantic is not None:
        return semantic

    # Optional Phase B: neural mapper
    try:
        from autist_bot.mapper import neural_parse  # noqa: WPS433

        neural = neural_parse(text)
        if neural is not None and neural.intent != Intent.UNKNOWN:
            return neural
    except ImportError:
        pass

    return result


def try_neural_mapper_available() -> bool:
    try:
        from autist_bot.mapper import mapper_available  # noqa: WPS433

        return mapper_available()
    except ImportError:
        return False
