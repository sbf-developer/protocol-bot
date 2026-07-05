"""Protocol responses → friendly natural language."""

from __future__ import annotations

import random
from typing import Any

from autist_bot.data import (
    ANYTHING_ELSE,
    APOLOGY,
    COMPLIMENT,
    CONFUSED,
    DIVIDE_BY_ZERO,
    GREET_WITH_NAME,
    HELP_EXTENDED,
    HOW_WORKS,
    INSULT,
    LIST_VARS,
    LIST_VARS_EMPTY,
    MOOD_RESPONSES,
    NAME_GET,
    NAME_SET,
    NAME_UNKNOWN,
    THANKS_AFTER_TASK,
    THANKS_GENERAL,
    TIME_TEMPLATES,
    UNKNOWN_HINTS,
)
from autist_bot.data_catalog import (
    ANOTHER_EMPTY,
    CHALLENGE_INTROS,
    COMPARE,
    COMPARE_EQUAL,
    COUNT,
    ENCOURAGEMENT,
    FLIP,
    MORE_MOODS,
    OPINION,
    RANDOM_NUM,
    REVERSE,
    RIDDLE_NONE,
    RIDDLE_REVEAL,
    ROLL,
    STORY_INTROS,
    WEATHER,
)
from autist_bot.data_hybrid import (
    BOT_STATUS,
    CAPABILITY,
    CAPABILITY_SNIPPET,
    REPAIR_TOPIC,
    REPAIR_UNKNOWN,
    REPAIR_WHY,
)
from autist_bot.data_catalog_v2 import (
    ASCII_ART,
    EIGHT_BALL_TEMPLATES,
    PALINDROME_NO,
    PALINDROME_YES,
    PICK_ONE,
    PRAISE_USER,
    RPS_WIN,
    WORD_STATS as WORD_STATS_TPL,
    WYR_TEMPLATES,
)
from autist_bot.protocol import Intent, ProtocolResponse, Register


class FriendlyRenderer:
    """
    Maps internal protocol to user-facing English.

    Uses template pools + session context for variety without an LM.
    Factual outputs (EXPR, NEST, COPY) use slot-locked templates only.
    """

    def __init__(self, seed: int | None = None) -> None:
        self._rng = random.Random(seed)

    def render(
        self,
        protocol: ProtocolResponse,
        context: dict[str, Any] | None = None,
        register: Register = Register.NEUTRAL,
    ) -> str:
        context = context or {}
        intent = protocol.intent

        if intent in (Intent.ADD, Intent.SUBTRACT, Intent.MULTIPLY, Intent.DIVIDE):
            return self._render_expr(protocol, register)
        if intent == Intent.NEST:
            return self._render_nest(protocol, register)
        if intent == Intent.COPY:
            return self._render_copy(protocol, register)
        if intent == Intent.SEQ:
            return self._render_seq(protocol, register)
        if intent in (Intent.VAR_SET, Intent.VAR_GET):
            return self._render_var(protocol, register)
        if intent == Intent.GREET:
            return self._render_greet(protocol, context, register)
        if intent == Intent.HELP:
            return self._render_help(register)
        if intent == Intent.JOKE:
            return f"Here's one:\n\n{protocol.slots.get('text', '...')}"
        if intent == Intent.FACT:
            return f"Fun fact:\n\n{protocol.slots.get('text', '...')}"
        if intent == Intent.QUOTE:
            return f"Quote:\n\n_{protocol.slots.get('text', '...')}_"
        if intent == Intent.RIDDLE:
            q = protocol.slots.get("question", "")
            return (
                f"Riddle:\n\n**{q}**\n\n"
                "Think it over — say `give up` or `what's the answer` when you're ready."
            )
        if intent == Intent.RIDDLE_ANSWER:
            ans = protocol.slots.get("answer")
            if not ans:
                return self._pick(RIDDLE_NONE[register], RIDDLE_NONE[Register.NEUTRAL])
            return self._format_pool(RIDDLE_REVEAL, register, answer=ans)
        if intent == Intent.STORY:
            intro = self._rng.choice(STORY_INTROS)
            return f"{intro}\n\n{protocol.slots.get('text', '...')}"
        if intent == Intent.RANDOM:
            return self._format_pool(
                RANDOM_NUM, register,
                n=protocol.slots["n"], lo=protocol.slots["lo"], hi=protocol.slots["hi"],
            )
        if intent == Intent.FLIP:
            return self._format_pool(FLIP, register, result=protocol.slots["result"])
        if intent == Intent.ROLL:
            return self._format_pool(
                ROLL, register, result=protocol.slots["result"], sides=protocol.slots["sides"],
            )
        if intent == Intent.REVERSE:
            return self._format_pool(
                REVERSE, register,
                original=protocol.slots["original"], result=protocol.slots["result"],
            )
        if intent == Intent.COMPARE:
            if protocol.slots.get("equal"):
                return self._format_pool(
                    COMPARE_EQUAL, register, a=protocol.slots["a"], b=protocol.slots["b"],
                )
            return self._format_pool(
                COMPARE, register,
                big=protocol.slots["big"], small=protocol.slots["small"],
            )
        if intent == Intent.WEATHER:
            return self._pick(WEATHER[register], WEATHER[Register.NEUTRAL])
        if intent == Intent.CHALLENGE:
            return self._format_pool(
                CHALLENGE_INTROS, register,
                a=protocol.slots["a"], b=protocol.slots["b"], op_word=protocol.slots["op_word"],
            )
        if intent == Intent.OPINION:
            return self._format_pool(OPINION, register, topic=protocol.slots.get("topic", "that"))
        if intent == Intent.COUNT:
            start, end = int(protocol.slots["start"]), int(protocol.slots["end"])
            seq = ", ".join(str(i) for i in range(start, end + 1))
            return self._format_pool(COUNT, register, sequence=seq)
        if intent == Intent.ENCOURAGE:
            return self._pick(ENCOURAGEMENT[register], ENCOURAGEMENT[Register.NEUTRAL])
        if intent == Intent.WYR:
            return self._format_pool(
                WYR_TEMPLATES, register, a=protocol.slots["a"], b=protocol.slots["b"],
            )
        if intent == Intent.ICEBREAKER:
            return f"Icebreaker:\n\n{protocol.slots.get('text', '')}"
        if intent == Intent.TONGUE_TWISTER:
            return f"Try this three times fast:\n\n**{protocol.slots.get('text', '')}**"
        if intent == Intent.PROVERB:
            return f"Proverb:\n\n_{protocol.slots.get('text', '')}_"
        if intent == Intent.PHILOSOPHY:
            return f"Philosophy bite:\n\n{protocol.slots.get('text', '')}"
        if intent == Intent.USELESS_FACT:
            return protocol.slots.get("text", "")
        if intent == Intent.EIGHT_BALL:
            q = protocol.slots.get("question", "")
            prefix = f"You asked: _{q}_\n\n" if q and q != "..." else ""
            ans = self._format_pool(EIGHT_BALL_TEMPLATES, register, answer=protocol.slots["answer"])
            return prefix + ans
        if intent == Intent.RPS:
            outcome = protocol.slots["outcome"]
            if outcome == "tie":
                outcome_text = "It's a tie!"
            elif outcome == "you win":
                outcome_text = "You win!"
            else:
                outcome_text = "I win this round."
            return self._format_pool(
                RPS_WIN, register,
                user=protocol.slots["user"], bot=protocol.slots["bot"], outcome=outcome_text,
            )
        if intent == Intent.PRAISE_USER:
            return self._pick(PRAISE_USER[register], PRAISE_USER[Register.NEUTRAL])
        if intent == Intent.HAIKU:
            return f"Haiku:\n\n{protocol.slots.get('text', '')}"
        if intent == Intent.PALINDROME:
            if protocol.slots.get("is_palindrome"):
                return self._format_pool(PALINDROME_YES, register, word=protocol.slots["word"])
            return self._format_pool(
                PALINDROME_NO, register,
                word=protocol.slots["word"], rev=protocol.slots["reversed"],
            )
        if intent == Intent.WORD_STATS:
            return self._format_pool(
                WORD_STATS_TPL, register,
                word=protocol.slots["word"],
                letters=protocol.slots["letters"],
                syllables=protocol.slots["syllables"],
            )
        if intent == Intent.ASCII:
            name = str(protocol.slots.get("name", "bot"))
            art = ASCII_ART.get(name, ASCII_ART["bot"])
            return f"ASCII `{name}`:\n\n```\n{art}\n```"
        if intent == Intent.PICK:
            return self._format_pool(
                PICK_ONE, register,
                choice=protocol.slots["choice"], a=protocol.slots["a"], b=protocol.slots["b"],
            )
        if intent == Intent.ASK_CAPABILITY:
            topic = str(protocol.slots.get("topic", "general"))
            pools = CAPABILITY.get(topic, CAPABILITY["general"])
            return self._pick(pools[register], pools[Register.NEUTRAL])
        if intent == Intent.BOT_STATUS:
            line = str(protocol.slots.get("session_line", ""))
            tpl = self._pick(BOT_STATUS[register], BOT_STATUS[Register.NEUTRAL])
            return tpl.format(session_line=line)
        if intent == Intent.REPAIR:
            return self._render_repair(protocol, register)
        if intent == Intent.UNKNOWN:
            return self._render_repair(
                ProtocolResponse.content(
                    Intent.REPAIR,
                    kind="unknown",
                    query=protocol.slots.get("query", "that"),
                    raw_query=protocol.slots.get("raw", "that"),
                ),
                register,
            )
        if intent == Intent.ANOTHER:
            return self._pick(ANOTHER_EMPTY[register], ANOTHER_EMPTY[Register.NEUTRAL])
        if intent == Intent.TIP:
            return f"Tip: {protocol.slots.get('text', 'Try saying help!')}"
        if intent == Intent.MOOD:
            return self._render_mood(protocol, register)
        if intent == Intent.TIME:
            return self._render_time(protocol, register)
        if intent == Intent.NAME_SET:
            return self._format_pool(NAME_SET, register, name=protocol.slots["name"])
        if intent == Intent.NAME_GET:
            if "NAME_UNKNOWN" in protocol.tags:
                return self._pick(NAME_UNKNOWN[register], NAME_UNKNOWN[Register.NEUTRAL])
            return self._format_pool(NAME_GET, register, name=protocol.slots["name"])
        if intent == Intent.LIST_VARS:
            return self._render_list_vars(protocol, register)
        if intent == Intent.ANYTHING_ELSE:
            return self._pick(ANYTHING_ELSE[register], ANYTHING_ELSE[Register.NEUTRAL])
        if intent == Intent.HOW_WORKS:
            return self._pick(HOW_WORKS[register], HOW_WORKS[Register.NEUTRAL])
        if intent == Intent.CONFUSED:
            return self._pick(CONFUSED[register], CONFUSED[Register.NEUTRAL])
        if intent == Intent.COMPLIMENT:
            return self._pick(COMPLIMENT[register], COMPLIMENT[Register.NEUTRAL])
        if intent == Intent.APOLOGY:
            return self._pick(APOLOGY[register], APOLOGY[Register.NEUTRAL])
        if intent == Intent.INSULT:
            return self._pick(INSULT[register], INSULT[Register.NEUTRAL])
        if intent == Intent.BYE:
            return self._pick(_BYE[register], _BYE[Register.NEUTRAL])
        if intent == Intent.THANKS:
            return self._render_thanks(protocol, register)
        if intent == Intent.WHO:
            return self._pick(_WHO[register], _WHO[Register.NEUTRAL])
        if intent in (Intent.CONFIRM, Intent.DENY):
            return self._render_confirm(protocol, register)
        if intent == Intent.REPEAT:
            return self._render_repeat(protocol, context, register)
        if protocol.tags and "VAR_NOT_FOUND" in protocol.tags:
            name = protocol.slots.get("name", "?")
            return f"I don't have a variable called `{name}` yet. Try: set {name} to 42"
        if protocol.tags and "DIVIDE_BY_ZERO" in protocol.tags:
            a, b = protocol.slots["a"], protocol.slots["b"]
            return self._format_pool(DIVIDE_BY_ZERO, register, a=a, b=b)
        return self._pick(UNKNOWN_HINTS[register], UNKNOWN_HINTS[Register.NEUTRAL])

    def _pick(self, pool: list[str], fallback: list[str] | None = None) -> str:
        source = pool if pool else (fallback or ["Okay."])
        return self._rng.choice(source)

    def _format_pool(
        self, pools: dict[Register, list[str]], register: Register, **kwargs: object
    ) -> str:
        tpl = self._pick(pools[register], pools[Register.NEUTRAL])
        return tpl.format(**kwargs)

    def _render_repair(self, protocol: ProtocolResponse, register: Register) -> str:
        kind = str(protocol.slots.get("kind", "unknown"))
        if kind == "why":
            return self._pick(REPAIR_WHY[register], REPAIR_WHY[Register.NEUTRAL])
        if kind == "topic_hint":
            topic = str(protocol.slots.get("topic", "general"))
            snippet = CAPABILITY_SNIPPET.get(topic, CAPABILITY_SNIPPET["general"])
            return self._format_pool(
                REPAIR_TOPIC, register, topic=topic, capability_snippet=snippet,
            )
        query = str(protocol.slots.get("query", "that"))
        raw = str(protocol.slots.get("raw_query", protocol.slots.get("raw", query)))
        return self._format_pool(REPAIR_UNKNOWN, register, query=query, raw=raw)

    def _render_greet(
        self,
        protocol: ProtocolResponse,
        context: dict[str, Any],
        register: Register,
    ) -> str:
        name = protocol.slots.get("name") or context.get("user_name")
        if name and context.get("greet_count", 0) > 0:
            return self._format_pool(GREET_WITH_NAME, register, name=name)

        greet_count = context.get("greet_count", 0)
        time_of_day = context.get("time_of_day", "day")
        after_task = context.get("after_task", False)

        if greet_count > 1 and after_task:
            pool = _GREET_RETURN[register] or _GREET_RETURN[Register.NEUTRAL]
        elif greet_count > 1:
            pool = _GREET_AGAIN[register] or _GREET_AGAIN[Register.NEUTRAL]
        elif time_of_day == "morning":
            pool = _GREET_MORNING[register] or _GREET_MORNING[Register.NEUTRAL]
        elif time_of_day == "evening":
            pool = _GREET_EVENING[register] or _GREET_EVENING[Register.NEUTRAL]
        else:
            pool = _GREET_FIRST[register] or _GREET_FIRST[Register.NEUTRAL]

        return self._pick(pool)

    def _render_help(self, register: Register) -> str:
        return self._pick(HELP_EXTENDED[register], HELP_EXTENDED[Register.NEUTRAL])

    def _render_thanks(self, protocol: ProtocolResponse, register: Register) -> str:
        if protocol.slots.get("after_task"):
            return self._pick(THANKS_AFTER_TASK[register], THANKS_AFTER_TASK[Register.NEUTRAL])
        return self._pick(THANKS_GENERAL[register], THANKS_GENERAL[Register.NEUTRAL])

    def _render_mood(self, protocol: ProtocolResponse, register: Register) -> str:
        mood = str(protocol.slots.get("mood", "bored"))
        pools = MOOD_RESPONSES.get(mood) or MORE_MOODS.get(mood) or MOOD_RESPONSES["bored"]
        return self._pick(pools[register], pools[Register.NEUTRAL])

    def _render_time(self, protocol: ProtocolResponse, register: Register) -> str:
        return self._format_pool(
            TIME_TEMPLATES,
            register,
            time=protocol.slots["time"],
            date=protocol.slots["date"],
        )

    def _render_list_vars(self, protocol: ProtocolResponse, register: Register) -> str:
        variables: dict[str, int] = protocol.slots.get("variables", {})
        if not variables:
            return self._pick(LIST_VARS_EMPTY[register], LIST_VARS_EMPTY[Register.NEUTRAL])
        var_list = "\n".join(f"• `{k}` = **{v}**" for k, v in sorted(variables.items()))
        return self._format_pool(LIST_VARS, register, var_list=var_list)

    def _render_expr(self, protocol: ProtocolResponse, register: Register) -> str:
        a = protocol.slots["a"]
        b = protocol.slots["b"]
        op = protocol.slots["op"]
        result = protocol.slots["sum"]
        op_word = {"+": "plus", "-": "minus", "*": "times", "/": "divided by"}.get(str(op), str(op))

        templates = _EXPR[register] or _EXPR[Register.NEUTRAL]
        tpl = self._rng.choice(templates)
        return tpl.format(a=a, b=b, op=op, op_word=op_word, result=result)

    def _render_nest(self, protocol: ProtocolResponse, register: Register) -> str:
        nested = protocol.slots["nested"]
        depth = protocol.slots["depth"]
        templates = _NEST[register] or _NEST[Register.NEUTRAL]
        return self._rng.choice(templates).format(nested=nested, depth=depth)

    def _render_copy(self, protocol: ProtocolResponse, register: Register) -> str:
        payload = protocol.slots["payload"]
        templates = _COPY[register] or _COPY[Register.NEUTRAL]
        return self._rng.choice(templates).format(payload=payload)

    def _render_seq(self, protocol: ProtocolResponse, register: Register) -> str:
        numbers = protocol.slots["numbers"]
        templates = _SEQ[register] or _SEQ[Register.NEUTRAL]
        return self._rng.choice(templates).format(numbers=numbers)

    def _render_var(self, protocol: ProtocolResponse, register: Register) -> str:
        name = protocol.slots["name"]
        value = protocol.slots["value"]
        templates = _VAR[register] or _VAR[Register.NEUTRAL]
        return self._rng.choice(templates).format(name=name, value=value)

    def _render_confirm(self, protocol: ProtocolResponse, register: Register) -> str:
        confirmed = protocol.slots.get("confirmed", True)
        pool = _CONFIRM_YES if confirmed else _CONFIRM_NO
        return self._pick(pool[register], pool[Register.NEUTRAL])

    def _render_repeat(
        self,
        protocol: ProtocolResponse,
        context: dict[str, Any],
        register: Register,
    ) -> str:
        if "NO_PRIOR" in protocol.tags:
            return self._pick(_REPEAT_EMPTY[register], _REPEAT_EMPTY[Register.NEUTRAL])
        last = context.get("last_friendly")
        if last:
            prefix = self._pick(_REPEAT_PREFIX[register], _REPEAT_PREFIX[Register.NEUTRAL])
            return f"{prefix} {last}"
        return self._render(protocol, context, register)


def _pools(*lines: str) -> dict[Register, list[str]]:
    return {
        Register.CASUAL: list(lines),
        Register.FORMAL: list(lines),
        Register.NEUTRAL: list(lines),
    }


_GREET_FIRST: dict[Register, list[str]] = {
    Register.CASUAL: [
        "Hey! I'm good — ready when you are. Want help with math, brackets, or copy tasks?",
        "Yo! All systems go. I can add numbers, nest brackets, copy strings — just ask.",
        "Hi there! Doing great. Try something like `what is 12 plus 7` or `nest x depth 3`.",
    ],
    Register.FORMAL: [
        "Hello. I am functioning normally and ready to assist. I support arithmetic, bracket nesting, sequences, and copy operations.",
        "Good day. Status is ready. Please let me know how I may help you today.",
    ],
    Register.NEUTRAL: [
        "Hey! I'm doing well — ready when you are. I can help with math, nesting, sequences, and more.",
        "Hello! I'm ready. Try: add 12 and 7, nest x 3 deep, or copy 10110.",
        "Hi! All good here. Ask me for math, bracket nesting, or say `help` to see everything I can do.",
    ],
}

_GREET_AGAIN: dict[Register, list[str]] = {
    Register.CASUAL: [
        "Hey again! Still here — what's next?",
        "Yo, back for more? Hit me with a task.",
    ],
    Register.FORMAL: [
        "Hello again. I remain available to assist.",
    ],
    Register.NEUTRAL: [
        "Hi again! Still here if you need anything.",
        "Hello! What would you like to do next?",
    ],
}

_GREET_RETURN: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Welcome back! Ready for another task?",
        "Hi! Nice to see you again — want to try something else?",
    ],
    Register.CASUAL: ["Hey! Ready for round two?"],
    Register.FORMAL: ["Welcome back. How may I assist you further?"],
}

_GREET_MORNING: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Good morning! I'm ready to help with math, nesting, or whatever you need.",
        "Morning! Bright and ready — what can I do for you?",
    ],
    Register.FORMAL: ["Good morning. I am ready to assist you today."],
    Register.CASUAL: ["Mornin'! What's the plan?"],
}

_GREET_EVENING: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Good evening! Still sharp — ask me anything.",
        "Evening! Ready when you are.",
    ],
    Register.FORMAL: ["Good evening. How may I help you?"],
    Register.CASUAL: ["Hey, evening! What do you need?"],
}

_HELP: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Here's what I can do:\n\n"
        "• **Math** — `what is 12 plus 7`, `15 times 3`, `20 minus 8`\n"
        "• **Nest** — `nest x depth 3`, `wrap hello in 4 brackets`\n"
        "• **Copy** — `copy 10110`, `echo hello`\n"
        "• **Sequence** — `sequence start 3 step 4 length 6`\n"
        "• **Variables** — `set score to 100`, `get variable score`\n\n"
        "Plus greetings, thanks, and goodbye. Just talk naturally!",
        "I'm a protocol bot — I understand structured tasks and casual chat.\n\n"
        "Try: `add twelve and seven`, `nest x 5 deep`, or `hi how are you?`",
    ],
    Register.FORMAL: [
        "I am capable of the following operations:\n"
        "• Arithmetic (addition, subtraction, multiplication)\n"
        "• Bracket nesting to specified depth\n"
        "• String copy/echo\n"
        "• Numeric sequence generation\n"
        "• Variable storage and retrieval\n\n"
        "Please state your request at any time.",
    ],
    Register.CASUAL: [
        "I got you:\n"
        "• math (`12 plus 7`)\n"
        "• brackets (`nest x depth 3`)\n"
        "• copy stuff (`copy 10110`)\n"
        "• sequences + variables\n"
        "Just type naturally!",
    ],
}

_BYE: dict[Register, list[str]] = _pools(
    "Goodbye! Come back anytime.",
    "See you later! 👋",
    "Bye! It was nice chatting.",
)

_THANKS: dict[Register, list[str]] = _pools(
    "You're welcome! Happy to help.",
    "Anytime! Let me know if you need anything else.",
    "Glad I could help!",
)

_WHO: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "I'm Autist Bot — a protocol English assistant. I speak in structured intents internally, "
        "but I try to sound natural on the outside. Built for clear, literal conversation in a focused domain.",
        "I'm a small local chatbot that uses pre-defined grammar + friendly templates. "
        "No cloud, no massive training — just explicit rules and honest limits.",
    ],
    Register.FORMAL: [
        "I am Autist Bot, a protocol-based conversational assistant operating locally on your machine. "
        "I handle arithmetic, bracket nesting, copy tasks, and structured dialogue.",
    ],
    Register.CASUAL: [
        "I'm Autist Bot — your local protocol nerd. I do math, brackets, copy tasks, and chill chat. "
        "Everything runs on your machine.",
    ],
}

_UNKNOWN: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "I'm not sure I got that. Try `help` to see what I can do, or ask something like `what is 5 plus 9`.",
        "Hmm, I didn't understand. I can help with math, nesting, copy — say `help` for the full list.",
    ],
    Register.FORMAL: [
        "I was unable to parse your request. Please try rephrasing or type `help` for available commands.",
    ],
    Register.CASUAL: [
        "Didn't catch that — try `help` or hit me with some math?",
    ],
}

_EXPR: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "That's {a} {op_word} {b} = **{result}**.",
        "{a} {op_word} {b} equals **{result}**.",
        "Got it: {a}{op}{b} = **{result}**.",
    ],
    Register.FORMAL: [
        "The result of {a} {op_word} {b} is {result}.",
    ],
    Register.CASUAL: [
        "{a} {op_word} {b} = **{result}** ✓",
        "Easy — that's **{result}**.",
    ],
}

_NEST: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Nested to depth {depth}: `{nested}` ✓",
        "Here you go: `{nested}` — {depth} levels deep.",
    ],
    Register.FORMAL: [
        "Bracket nesting complete. Result: {nested} (depth {depth}).",
    ],
    Register.CASUAL: [
        "`{nested}` — done!",
    ],
}

_COPY: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Copied: `{payload}`",
        "`{payload}` → `{payload}` ✓",
    ],
    Register.FORMAL: [
        "Copy operation complete. Output: {payload}",
    ],
    Register.CASUAL: [
        "Got it: `{payload}`",
    ],
}

_SEQ: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Sequence: **{numbers}**",
        "Here is your sequence: {numbers}",
    ],
    Register.FORMAL: [
        "Generated sequence: {numbers}",
    ],
    Register.CASUAL: [
        "Seq: {numbers}",
    ],
}

_VAR: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Variable `{name}` = **{value}**",
        "Stored: {name} is now {value}.",
    ],
    Register.FORMAL: [
        "Variable {name} has value {value}.",
    ],
    Register.CASUAL: [
        "{name} = {value} ✓",
    ],
}

_CONFIRM_YES: dict[Register, list[str]] = _pools("Got it — yes.", "Confirmed.", "Right!")
_CONFIRM_NO: dict[Register, list[str]] = _pools("Okay — no.", "Understood, that's not right.", "Noted.")

_REPEAT_EMPTY: dict[Register, list[str]] = _pools(
    "Nothing to repeat yet — ask me something first!",
    "I don't have a previous answer. Try a math question or `help`.",
)

_REPEAT_PREFIX: dict[Register, list[str]] = _pools("Sure:", "Again:", "Last answer:")
