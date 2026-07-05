"""End-to-end chat pipeline."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from autist_bot.executor import Executor
from autist_bot.nlu import parse_hybrid
from autist_bot.data_hybrid import FOLLOW_UP
from autist_bot.protocol import Intent, Register
from autist_bot.renderer import FriendlyRenderer
from autist_bot.session import SessionStore


@dataclass
class ChatResult:
    friendly: str
    internal: str
    intent: str
    slots: dict[str, Any]
    register: str
    session_id: str
    turn: int


class ChatPipeline:
    def __init__(self, session_store: SessionStore | None = None) -> None:
        self.sessions = session_store or SessionStore()
        self.executor = Executor()
        self.renderer = FriendlyRenderer()

    def handle(self, message: str, session_id: str = "default") -> ChatResult:
        session = self.sessions.get_or_create(session_id)
        parsed = parse_hybrid(message, session)
        protocol = self.executor.execute(parsed, session)

        context = session.context_hints()

        render_target = protocol
        if parsed.intent == Intent.REPEAT and session.last_protocol:
            render_target = session.last_protocol

        friendly = self.renderer.render(render_target, context, parsed.register)

        if parsed.intent == Intent.REPEAT:
            if "NO_PRIOR" in protocol.tags:
                friendly = self.renderer.render(protocol, context, parsed.register)
            elif session.last_protocol:
                from autist_bot.renderer import _REPEAT_PREFIX

                prefix = self.renderer._pick(
                    _REPEAT_PREFIX[parsed.register],
                    _REPEAT_PREFIX[Register.NEUTRAL],
                )
                friendly = f"{prefix} {friendly}"

        session.record_turn(message, protocol.intent, protocol)

        # Optional proactive follow-up after tasks
        follow_key = protocol.intent.value
        if follow_key in FOLLOW_UP and self.renderer._rng.random() < 0.55:
            friendly = f"{friendly}\n\n{self.renderer._rng.choice(FOLLOW_UP[follow_key])}"

        return ChatResult(
            friendly=friendly,
            internal=protocol.to_protocol_string(),
            intent=protocol.intent.value,
            slots=dict(protocol.slots),
            register=parsed.register.value,
            session_id=session_id,
            turn=session.turn_count,
        )

    def reset_session(self, session_id: str) -> None:
        self.sessions.delete(session_id)
