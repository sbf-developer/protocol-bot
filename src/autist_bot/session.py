"""Session state for context-aware replies."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

from autist_bot.protocol import Intent, ProtocolResponse


@dataclass
class SessionState:
    session_id: str
    greet_count: int = 0
    turn_count: int = 0
    last_intent: Intent | None = None
    last_protocol: ProtocolResponse | None = None
    last_user_message: str = ""
    variables: dict[str, int] = field(default_factory=dict)
    user_name: str | None = None
    joke_index: int = 0
    fact_index: int = 0
    tip_index: int = 0
    quote_index: int = 0
    riddle_index: int = 0
    story_index: int = 0
    wyr_index: int = 0
    proverb_index: int = 0
    useless_index: int = 0
    twister_index: int = 0
    icebreaker_index: int = 0
    philosophy_index: int = 0
    last_content_type: str | None = None
    pending_riddle_answer: str | None = None
    challenge_answer: int | None = None
    created_at: datetime = field(default_factory=datetime.now)
    last_task_intent: Intent | None = None

    def record_turn(
        self,
        user_message: str,
        intent: Intent,
        protocol: ProtocolResponse,
    ) -> None:
        self.turn_count += 1
        self.last_user_message = user_message
        self.last_intent = intent
        self.last_protocol = protocol
        if intent == Intent.GREET:
            self.greet_count += 1
        if intent in (
            Intent.ADD,
            Intent.SUBTRACT,
            Intent.MULTIPLY,
            Intent.DIVIDE,
            Intent.NEST,
            Intent.COPY,
            Intent.SEQ,
            Intent.VAR_SET,
        ):
            self.last_task_intent = intent

    def set_variable(self, name: str, value: int) -> None:
        self.variables[name] = value

    def get_variable(self, name: str) -> int | None:
        return self.variables.get(name)

    def next_joke_index(self, total: int) -> int:
        idx = self.joke_index % total
        self.joke_index += 1
        return idx

    def next_fact_index(self, total: int) -> int:
        idx = self.fact_index % total
        self.fact_index += 1
        return idx

    def next_tip_index(self, total: int) -> int:
        idx = self.tip_index % total
        self.tip_index += 1
        return idx

    def next_quote_index(self, total: int) -> int:
        idx = self.quote_index % total
        self.quote_index += 1
        return idx

    def next_riddle_index(self, total: int) -> int:
        idx = self.riddle_index % total
        self.riddle_index += 1
        return idx

    def next_story_index(self, total: int) -> int:
        idx = self.story_index % total
        self.story_index += 1
        return idx

    def _next(self, attr: str, total: int) -> int:
        current = getattr(self, attr)
        idx = current % total
        setattr(self, attr, current + 1)
        return idx

    def next_wyr_index(self, total: int) -> int:
        return self._next("wyr_index", total)

    def next_proverb_index(self, total: int) -> int:
        return self._next("proverb_index", total)

    def next_useless_index(self, total: int) -> int:
        return self._next("useless_index", total)

    def next_twister_index(self, total: int) -> int:
        return self._next("twister_index", total)

    def next_icebreaker_index(self, total: int) -> int:
        return self._next("icebreaker_index", total)

    def next_philosophy_index(self, total: int) -> int:
        return self._next("philosophy_index", total)

    def set_content_type(self, content_type: str) -> None:
        self.last_content_type = content_type

    def set_pending_riddle(self, answer: str | None) -> None:
        self.pending_riddle_answer = answer

    def set_name(self, name: str) -> None:
        self.user_name = name.strip().title()

    def context_hints(self) -> dict[str, Any]:
        hour = datetime.now().hour
        if hour < 12:
            time_of_day = "morning"
        elif hour < 17:
            time_of_day = "afternoon"
        else:
            time_of_day = "evening"

        return {
            "greet_count": self.greet_count,
            "turn_count": self.turn_count,
            "is_first_message": self.turn_count == 0,
            "is_repeat_greet": self.greet_count > 0,
            "after_task": self.last_task_intent is not None,
            "last_task": self.last_task_intent.value if self.last_task_intent else None,
            "time_of_day": time_of_day,
            "has_variables": len(self.variables) > 0,
            "user_name": self.user_name,
        }


class SessionStore:
    def __init__(self) -> None:
        self._sessions: dict[str, SessionState] = {}

    def get_or_create(self, session_id: str) -> SessionState:
        if session_id not in self._sessions:
            self._sessions[session_id] = SessionState(session_id=session_id)
        return self._sessions[session_id]

    def delete(self, session_id: str) -> None:
        self._sessions.pop(session_id, None)

    def count(self) -> int:
        return len(self._sessions)
