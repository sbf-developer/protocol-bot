"""Protocol English — typed intents and structured responses."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class Intent(str, Enum):
    GREET = "GREET"
    ASK_STATUS = "ASK_STATUS"
    BYE = "BYE"
    THANKS = "THANKS"
    HELP = "HELP"
    WHO = "WHO"
    CONFIRM = "CONFIRM"
    DENY = "DENY"
    REPEAT = "REPEAT"
    ADD = "ADD"
    SUBTRACT = "SUBTRACT"
    MULTIPLY = "MULTIPLY"
    NEST = "NEST"
    COPY = "COPY"
    SEQ = "SEQ"
    VAR_SET = "VAR_SET"
    VAR_GET = "VAR_GET"
    DIVIDE = "DIVIDE"
    JOKE = "JOKE"
    FACT = "FACT"
    TIP = "TIP"
    CONFUSED = "CONFUSED"
    ANYTHING_ELSE = "ANYTHING_ELSE"
    HOW_WORKS = "HOW_WORKS"
    COMPLIMENT = "COMPLIMENT"
    MOOD = "MOOD"
    APOLOGY = "APOLOGY"
    INSULT = "INSULT"
    TIME = "TIME"
    LIST_VARS = "LIST_VARS"
    NAME_SET = "NAME_SET"
    NAME_GET = "NAME_GET"
    QUOTE = "QUOTE"
    RIDDLE = "RIDDLE"
    RIDDLE_ANSWER = "RIDDLE_ANSWER"
    STORY = "STORY"
    RANDOM = "RANDOM"
    FLIP = "FLIP"
    ROLL = "ROLL"
    REVERSE = "REVERSE"
    COMPARE = "COMPARE"
    ANOTHER = "ANOTHER"
    WEATHER = "WEATHER"
    CHALLENGE = "CHALLENGE"
    OPINION = "OPINION"
    COUNT = "COUNT"
    ENCOURAGE = "ENCOURAGE"
    WYR = "WYR"
    ICEBREAKER = "ICEBREAKER"
    TONGUE_TWISTER = "TONGUE_TWISTER"
    PROVERB = "PROVERB"
    PHILOSOPHY = "PHILOSOPHY"
    USELESS_FACT = "USELESS_FACT"
    EIGHT_BALL = "EIGHT_BALL"
    RPS = "RPS"
    PRAISE_USER = "PRAISE_USER"
    HAIKU = "HAIKU"
    PALINDROME = "PALINDROME"
    WORD_STATS = "WORD_STATS"
    ASCII = "ASCII"
    PICK = "PICK"
    ASK_CAPABILITY = "ASK_CAPABILITY"
    BOT_STATUS = "BOT_STATUS"
    REPAIR = "REPAIR"
    UNKNOWN = "UNKNOWN"


class Register(str, Enum):
    CASUAL = "CASUAL"
    FORMAL = "FORMAL"
    NEUTRAL = "NEUTRAL"


@dataclass
class ParsedMessage:
    intent: Intent
    slots: dict[str, Any] = field(default_factory=dict)
    register: Register = Register.NEUTRAL
    raw: str = ""
    confidence: float = 1.0


@dataclass
class ProtocolResponse:
    """Internal protocol representation before friendly rendering."""

    tags: list[str]
    slots: dict[str, Any] = field(default_factory=dict)
    intent: Intent = Intent.UNKNOWN

    def to_protocol_string(self) -> str:
        parts = list(self.tags)
        for key, value in self.slots.items():
            if value is not None and key not in ("intent",):
                parts.append(f"{key.upper()}={value}")
        return " ".join(parts)

    @classmethod
    def greet(cls, status: str = "READY", capabilities: list[str] | None = None) -> ProtocolResponse:
        caps = capabilities or ["MATH", "NEST", "COPY", "SEQ"]
        return cls(
            tags=["RESPONSE", "HELLO", f"STATUS={status}"],
            slots={"capability": ",".join(caps)},
            intent=Intent.GREET,
        )

    @classmethod
    def result_expr(cls, a: int, b: int, op: str, result: int) -> ProtocolResponse:
        op_sym = {"ADD": "+", "SUBTRACT": "-", "MULTIPLY": "*", "DIVIDE": "/"}.get(op, op)
        intent_map = {
            "ADD": Intent.ADD,
            "SUBTRACT": Intent.SUBTRACT,
            "MULTIPLY": Intent.MULTIPLY,
            "DIVIDE": Intent.DIVIDE,
        }
        return cls(
            tags=["RESULT", "EXPR"],
            slots={"a": a, "b": b, "op": op_sym, "sum": result},
            intent=intent_map.get(op, Intent.ADD),
        )

    @classmethod
    def result_nest(cls, depth: int, inner: str, nested: str) -> ProtocolResponse:
        return cls(
            tags=["RESULT", "NEST", "OK"],
            slots={"depth": depth, "inner": inner, "nested": nested},
            intent=Intent.NEST,
        )

    @classmethod
    def result_copy(cls, payload: str) -> ProtocolResponse:
        return cls(
            tags=["RESULT", "COPY"],
            slots={"payload": payload},
            intent=Intent.COPY,
        )

    @classmethod
    def result_seq(cls, numbers: list[int]) -> ProtocolResponse:
        return cls(
            tags=["RESULT", "SEQ"],
            slots={"numbers": " ".join(str(n) for n in numbers)},
            intent=Intent.SEQ,
        )

    @classmethod
    def result_var(cls, name: str, value: int) -> ProtocolResponse:
        return cls(
            tags=["RESULT", "VAR"],
            slots={"name": name, "value": value},
            intent=Intent.VAR_SET,
        )

    @classmethod
    def help_response(cls) -> ProtocolResponse:
        return cls(
            tags=["RESPONSE", "HELP"],
            slots={
                "capability": "ADD,SUBTRACT,MULTIPLY,NEST,COPY,SEQ,VAR",
            },
            intent=Intent.HELP,
        )

    @classmethod
    def unknown(cls) -> ProtocolResponse:
        return cls(tags=["RESPONSE", "UNKNOWN"], intent=Intent.UNKNOWN)

    @classmethod
    def bye(cls) -> ProtocolResponse:
        return cls(tags=["RESPONSE", "BYE"], intent=Intent.BYE)

    @classmethod
    def thanks_ack(cls) -> ProtocolResponse:
        return cls(tags=["RESPONSE", "THANKS_ACK"], intent=Intent.THANKS)

    @classmethod
    def who(cls) -> ProtocolResponse:
        return cls(tags=["RESPONSE", "IDENTITY"], intent=Intent.WHO)

    @classmethod
    def confirm(cls, yes: bool) -> ProtocolResponse:
        return cls(
            tags=["RESPONSE", "CONFIRM" if yes else "DENY"],
            slots={"confirmed": yes},
            intent=Intent.CONFIRM if yes else Intent.DENY,
        )

    @classmethod
    def repeat(cls, last: ProtocolResponse | None) -> ProtocolResponse:
        if last is None:
            return cls(tags=["RESPONSE", "NO_PRIOR"], intent=Intent.REPEAT)
        return ProtocolResponse(
            tags=["RESPONSE", "REPEAT"] + last.tags,
            slots=dict(last.slots),
            intent=Intent.REPEAT,
        )

    @classmethod
    def joke(cls, text: str, index: int) -> ProtocolResponse:
        return cls(tags=["RESPONSE", "JOKE"], slots={"text": text, "index": index}, intent=Intent.JOKE)

    @classmethod
    def fact(cls, text: str, index: int) -> ProtocolResponse:
        return cls(tags=["RESPONSE", "FACT"], slots={"text": text, "index": index}, intent=Intent.FACT)

    @classmethod
    def tip(cls, text: str) -> ProtocolResponse:
        return cls(tags=["RESPONSE", "TIP"], slots={"text": text}, intent=Intent.TIP)

    @classmethod
    def mood(cls, mood: str) -> ProtocolResponse:
        return cls(tags=["RESPONSE", "MOOD"], slots={"mood": mood}, intent=Intent.MOOD)

    @classmethod
    def time(cls, time_str: str, date_str: str) -> ProtocolResponse:
        return cls(
            tags=["RESPONSE", "TIME"],
            slots={"time": time_str, "date": date_str},
            intent=Intent.TIME,
        )

    @classmethod
    def name_set(cls, name: str) -> ProtocolResponse:
        return cls(tags=["RESPONSE", "NAME_SET"], slots={"name": name}, intent=Intent.NAME_SET)

    @classmethod
    def name_get(cls, name: str) -> ProtocolResponse:
        return cls(tags=["RESPONSE", "NAME_GET"], slots={"name": name}, intent=Intent.NAME_GET)

    @classmethod
    def name_unknown(cls) -> ProtocolResponse:
        return cls(tags=["RESPONSE", "NAME_UNKNOWN"], intent=Intent.NAME_GET)

    @classmethod
    def list_vars(cls, variables: dict[str, int]) -> ProtocolResponse:
        return cls(
            tags=["RESPONSE", "LIST_VARS"],
            slots={"variables": variables},
            intent=Intent.LIST_VARS,
        )

    @classmethod
    def divide_error(cls, a: int, b: int) -> ProtocolResponse:
        return cls(
            tags=["RESPONSE", "DIVIDE_BY_ZERO"],
            slots={"a": a, "b": b},
            intent=Intent.DIVIDE,
        )

    @classmethod
    def content(cls, intent: Intent, **slots: object) -> ProtocolResponse:
        return cls(tags=["RESPONSE", intent.value], slots=dict(slots), intent=intent)

    @classmethod
    def social(cls, intent: Intent, **slots: object) -> ProtocolResponse:
        tag = intent.value
        return cls(tags=["RESPONSE", tag], slots=dict(slots), intent=intent)
