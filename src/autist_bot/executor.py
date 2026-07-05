"""Execute parsed intents → protocol responses."""

from __future__ import annotations

import random
import re
from datetime import datetime

from autist_bot.data import CONVERSATION_TIPS, FUN_FACTS, JOKES
from autist_bot.data_catalog import MICRO_STORIES, QUOTES, RIDDLES
from autist_bot.data_catalog_v2 import (
    EIGHT_BALL,
    HAIKU_SUBJECTS,
    HAIKU_TEMPLATES,
    ICEBREAKERS,
    MICRO_STORIES_WAVE3,
    PHILOSOPHY_BITES,
    PROVERBS,
    TONGUE_TWISTERS,
    USELESS_FACTS,
    WOULD_YOU_RATHER,
)
from autist_bot.parser import ParsedMessage
from autist_bot.protocol import Intent, ProtocolResponse
from autist_bot.session import SessionState

_rng = random.Random()

ALL_STORIES = MICRO_STORIES + MICRO_STORIES_WAVE3
RPS_BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}


class Executor:
    CAPABILITIES = ["MATH", "NEST", "COPY", "SEQ", "VAR", "CHAT", "JOKES", "FACTS"]

    def execute(self, parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
        handler = _HANDLERS.get(parsed.intent, _handle_unknown)
        return handler(parsed, session)


def _handle_greet(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    resp = ProtocolResponse.greet(status="READY", capabilities=Executor.CAPABILITIES)
    if session.user_name:
        resp.slots["name"] = session.user_name
    return resp


def _handle_help(_parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.help_response()


def _handle_bye(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    resp = ProtocolResponse.bye()
    if session.user_name:
        resp.slots["name"] = session.user_name
    return resp


def _handle_thanks(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    resp = ProtocolResponse.thanks_ack()
    resp.slots["after_task"] = session.last_task_intent is not None
    return resp


def _handle_who(_parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.who()


def _handle_confirm(_parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.confirm(yes=True)


def _handle_deny(_parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.confirm(yes=False)


def _handle_repeat(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.repeat(session.last_protocol)


def _handle_add(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    a, b = parsed.slots["a"], parsed.slots["b"]
    return ProtocolResponse.result_expr(a, b, "ADD", a + b)


def _handle_subtract(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    a, b = parsed.slots["a"], parsed.slots["b"]
    return ProtocolResponse.result_expr(a, b, "SUBTRACT", a - b)


def _handle_multiply(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    a, b = parsed.slots["a"], parsed.slots["b"]
    return ProtocolResponse.result_expr(a, b, "MULTIPLY", a * b)


def _handle_divide(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    a, b = int(parsed.slots["a"]), int(parsed.slots["b"])
    if b == 0:
        return ProtocolResponse.divide_error(a, b)
    result = a // b if a % b == 0 else round(a / b, 6)
    return ProtocolResponse.result_expr(a, b, "DIVIDE", result)


def _handle_nest(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    depth = int(parsed.slots.get("depth", 3))
    inner = str(parsed.slots.get("inner", "x"))
    open_b = "(" * depth
    close_b = ")" * depth
    nested = f"{open_b}{inner}{close_b}"
    return ProtocolResponse.result_nest(depth, inner, nested)


def _handle_copy(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    payload = str(parsed.slots.get("payload", ""))
    return ProtocolResponse.result_copy(payload)


def _handle_seq(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    start = int(parsed.slots.get("start", 0))
    step = int(parsed.slots.get("step", 1))
    length = int(parsed.slots.get("length", 6))
    numbers = [(start + i * step) % 100 for i in range(length)]
    return ProtocolResponse.result_seq(numbers)


def _handle_var_set(parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    name = str(parsed.slots["name"])
    value = int(parsed.slots["value"])
    session.set_variable(name, value)
    return ProtocolResponse.result_var(name, value)


def _handle_var_get(parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    name = str(parsed.slots["name"])
    value = session.get_variable(name)
    if value is None:
        return ProtocolResponse(
            tags=["RESPONSE", "VAR_NOT_FOUND"],
            slots={"name": name},
            intent=Intent.VAR_GET,
        )
    return ProtocolResponse.result_var(name, value)


def _handle_joke(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    idx = session.next_joke_index(len(JOKES))
    session.set_content_type("joke")
    session.set_pending_riddle(None)
    return ProtocolResponse.joke(JOKES[idx], idx)


def _handle_fact(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    idx = session.next_fact_index(len(FUN_FACTS))
    session.set_content_type("fact")
    return ProtocolResponse.fact(FUN_FACTS[idx], idx)


def _handle_quote(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    idx = session.next_quote_index(len(QUOTES))
    session.set_content_type("quote")
    return ProtocolResponse.content(Intent.QUOTE, text=QUOTES[idx], index=idx)


def _handle_riddle(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    idx = session.next_riddle_index(len(RIDDLES))
    r = RIDDLES[idx]
    session.set_content_type("riddle")
    session.set_pending_riddle(r["a"])
    return ProtocolResponse.content(Intent.RIDDLE, question=r["q"], answer=r["a"], index=idx)


def _handle_riddle_answer(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    if session.pending_riddle_answer:
        ans = session.pending_riddle_answer
        session.set_pending_riddle(None)
        return ProtocolResponse.content(Intent.RIDDLE_ANSWER, answer=ans)
    return ProtocolResponse.content(Intent.RIDDLE_ANSWER, answer=None)


def _handle_story(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    idx = session.next_story_index(len(ALL_STORIES))
    session.set_content_type("story")
    return ProtocolResponse.content(Intent.STORY, text=ALL_STORIES[idx], index=idx)


def _handle_another(parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    kind = str(parsed.slots.get("kind", "auto"))
    if kind == "auto":
        kind = session.last_content_type or "joke"
    dispatch = {
        "joke": _handle_joke,
        "fact": _handle_fact,
        "riddle": _handle_riddle,
        "quote": _handle_quote,
        "story": _handle_story,
        "proverb": _handle_proverb,
        "haiku": _handle_haiku,
        "wyr": _handle_wyr,
    }
    handler = dispatch.get(kind, _handle_joke)
    return handler(ParsedMessage(intent=Intent.JOKE), session)


def _syllables(word: str) -> int:
    word = word.lower()
    groups = re.findall(r"[aeiouy]+", word)
    return max(1, len(groups))


def _handle_wyr(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    idx = session.next_wyr_index(len(WOULD_YOU_RATHER))
    pair = WOULD_YOU_RATHER[idx]
    session.set_content_type("wyr")
    return ProtocolResponse.content(Intent.WYR, a=pair["a"], b=pair["b"], index=idx)


def _handle_icebreaker(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    idx = session.next_icebreaker_index(len(ICEBREAKERS))
    session.set_content_type("icebreaker")
    return ProtocolResponse.content(Intent.ICEBREAKER, text=ICEBREAKERS[idx], index=idx)


def _handle_twister(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    idx = session.next_twister_index(len(TONGUE_TWISTERS))
    session.set_content_type("twister")
    return ProtocolResponse.content(Intent.TONGUE_TWISTER, text=TONGUE_TWISTERS[idx], index=idx)


def _handle_proverb(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    idx = session.next_proverb_index(len(PROVERBS))
    session.set_content_type("proverb")
    return ProtocolResponse.content(Intent.PROVERB, text=PROVERBS[idx], index=idx)


def _handle_philosophy(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    idx = session.next_philosophy_index(len(PHILOSOPHY_BITES))
    session.set_content_type("philosophy")
    return ProtocolResponse.content(Intent.PHILOSOPHY, text=PHILOSOPHY_BITES[idx], index=idx)


def _handle_useless_fact(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    idx = session.next_useless_index(len(USELESS_FACTS))
    session.set_content_type("useless")
    return ProtocolResponse.content(Intent.USELESS_FACT, text=USELESS_FACTS[idx], index=idx)


def _handle_eight_ball(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    answer = _rng.choice(EIGHT_BALL)
    return ProtocolResponse.content(
        Intent.EIGHT_BALL, answer=answer, question=parsed.slots.get("question", "")
    )


def _handle_rps(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    choices = ["rock", "paper", "scissors"]
    bot = _rng.choice(choices)
    user = parsed.slots.get("user")
    if user not in choices:
        user = _rng.choice(choices)
    if bot == user:
        outcome = "tie"
    elif RPS_BEATS[user] == bot:
        outcome = "you win"
    else:
        outcome = "I win"
    return ProtocolResponse.content(Intent.RPS, user=user, bot=bot, outcome=outcome)


def _handle_praise_user(_parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.social(Intent.PRAISE_USER)


def _handle_haiku(parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    subject = str(parsed.slots.get("subject") or "").strip()
    if not subject:
        subject = _rng.choice(HAIKU_SUBJECTS)
    template = _rng.choice(HAIKU_TEMPLATES)
    text = template.format(s=subject)
    session.set_content_type("haiku")
    return ProtocolResponse.content(Intent.HAIKU, text=text, subject=subject)


def _handle_palindrome(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    word = str(parsed.slots.get("word", "")).lower()
    rev = word[::-1]
    is_pal = word == rev and len(word) > 0
    return ProtocolResponse.content(Intent.PALINDROME, word=word, reversed=rev, is_palindrome=is_pal)


def _handle_word_stats(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    word = str(parsed.slots.get("word", ""))
    clean = re.sub(r"[^a-zA-Z]", "", word)
    return ProtocolResponse.content(
        Intent.WORD_STATS,
        word=word,
        letters=len(clean),
        syllables=_syllables(clean) if clean else 0,
    )


def _handle_ascii(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    name = str(parsed.slots.get("name", "bot")).lower()
    return ProtocolResponse.content(Intent.ASCII, name=name)


def _handle_pick(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    a, b = str(parsed.slots["a"]), str(parsed.slots["b"])
    choice = _rng.choice([a, b])
    return ProtocolResponse.content(Intent.PICK, a=a, b=b, choice=choice)


def _handle_random(parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    lo = int(parsed.slots.get("lo", 1))
    hi = int(parsed.slots.get("hi", 100))
    if lo > hi:
        lo, hi = hi, lo
    n = _rng.randint(lo, hi)
    return ProtocolResponse.content(Intent.RANDOM, n=n, lo=lo, hi=hi)


def _handle_flip(_parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    result = _rng.choice(["heads", "tails"])
    return ProtocolResponse.content(Intent.FLIP, result=result)


def _handle_roll(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    sides = 6
    m = re.search(r"roll\s+(\d+)", parsed.raw.lower())
    if m:
        sides = max(2, min(int(m.group(1)), 100))
    result = _rng.randint(1, sides)
    return ProtocolResponse.content(Intent.ROLL, result=result, sides=sides)


def _handle_reverse(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    original = str(parsed.slots.get("text", ""))
    result = original[::-1]
    return ProtocolResponse.content(Intent.REVERSE, original=original, result=result)


def _handle_compare(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    a, b = int(parsed.slots["a"]), int(parsed.slots["b"])
    if a == b:
        return ProtocolResponse.content(Intent.COMPARE, a=a, b=b, equal=True)
    big, small = (a, b) if a > b else (b, a)
    return ProtocolResponse.content(Intent.COMPARE, a=a, b=b, big=big, small=small, equal=False)


def _handle_weather(_parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.social(Intent.WEATHER)


def _handle_challenge(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    ops = [
        ("ADD", "+", lambda a, b: a + b),
        ("SUBTRACT", "-", lambda a, b: a - b),
        ("MULTIPLY", "*", lambda a, b: a * b),
    ]
    op_name, op_sym, fn = _rng.choice(ops)
    a, b = _rng.randint(2, 25), _rng.randint(2, 12)
    if op_name == "SUBTRACT" and b > a:
        a, b = b, a
    result = fn(a, b)
    session.challenge_answer = result
    op_word = {"ADD": "plus", "SUBTRACT": "minus", "MULTIPLY": "times"}[op_name]
    return ProtocolResponse.content(
        Intent.CHALLENGE, a=a, b=b, op=op_sym, op_word=op_word, answer=result
    )


def _handle_opinion(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    topic = str(parsed.slots.get("topic", "that"))
    return ProtocolResponse.content(Intent.OPINION, topic=topic)


def _handle_count(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    start = int(parsed.slots.get("start", 1))
    end = int(parsed.slots.get("end", 10))
    if start > end:
        start, end = end, start
    end = min(end, start + 49)
    return ProtocolResponse.content(Intent.COUNT, start=start, end=end)


def _handle_encourage(_parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.social(Intent.ENCOURAGE)


def _handle_tip(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    idx = session.next_tip_index(len(CONVERSATION_TIPS))
    session.set_content_type("tip")
    return ProtocolResponse.tip(CONVERSATION_TIPS[idx])


def _handle_mood(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.mood(str(parsed.slots.get("mood", "bored")))


def _handle_time(_parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    now = datetime.now()
    time_str = now.strftime("%H:%M")
    date_str = now.strftime("%A, %B %d, %Y")
    return ProtocolResponse.time(time_str, date_str)


def _handle_name_set(parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    name = str(parsed.slots["name"])
    session.set_name(name)
    return ProtocolResponse.name_set(name)


def _handle_name_get(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    if session.user_name:
        return ProtocolResponse.name_get(session.user_name)
    return ProtocolResponse.name_unknown()


def _handle_list_vars(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.list_vars(dict(session.variables))


def _handle_social(intent: Intent) -> ProtocolResponse:
    return ProtocolResponse.social(intent)


def _handle_anything_else(_parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.social(Intent.ANYTHING_ELSE)


def _handle_how_works(_parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.social(Intent.HOW_WORKS)


def _handle_confused(_parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.social(Intent.CONFUSED)


def _handle_compliment(_parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.social(Intent.COMPLIMENT)


def _handle_apology(_parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.social(Intent.APOLOGY)


def _handle_insult(_parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.social(Intent.INSULT)


def _session_line(session: SessionState) -> str:
    if session.last_intent and session.turn_count > 1:
        label = session.last_intent.value.replace("_", " ").lower()
        return f"Last turn we handled **{label}**. "
    if session.turn_count <= 1:
        return "This is a fresh chat. "
    return ""


def _handle_capability(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    topic = str(parsed.slots.get("topic", "general"))
    return ProtocolResponse.content(Intent.ASK_CAPABILITY, topic=topic)


def _handle_bot_status(_parsed: ParsedMessage, session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.content(
        Intent.BOT_STATUS,
        session_line=_session_line(session),
        turn=session.turn_count,
        last_intent=session.last_intent.value if session.last_intent else None,
    )


def _handle_repair(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.content(Intent.REPAIR, **parsed.slots)


def _handle_unknown(parsed: ParsedMessage, _session: SessionState) -> ProtocolResponse:
    return ProtocolResponse.content(
        Intent.UNKNOWN,
        query=parsed.raw,
        raw=parsed.raw,
    )


_HANDLERS = {
    Intent.GREET: _handle_greet,
    Intent.ASK_STATUS: _handle_greet,
    Intent.HELP: _handle_help,
    Intent.BYE: _handle_bye,
    Intent.THANKS: _handle_thanks,
    Intent.WHO: _handle_who,
    Intent.CONFIRM: _handle_confirm,
    Intent.DENY: _handle_deny,
    Intent.REPEAT: _handle_repeat,
    Intent.ADD: _handle_add,
    Intent.SUBTRACT: _handle_subtract,
    Intent.MULTIPLY: _handle_multiply,
    Intent.DIVIDE: _handle_divide,
    Intent.NEST: _handle_nest,
    Intent.COPY: _handle_copy,
    Intent.SEQ: _handle_seq,
    Intent.VAR_SET: _handle_var_set,
    Intent.VAR_GET: _handle_var_get,
    Intent.JOKE: _handle_joke,
    Intent.FACT: _handle_fact,
    Intent.TIP: _handle_tip,
    Intent.MOOD: _handle_mood,
    Intent.TIME: _handle_time,
    Intent.NAME_SET: _handle_name_set,
    Intent.NAME_GET: _handle_name_get,
    Intent.LIST_VARS: _handle_list_vars,
    Intent.ANYTHING_ELSE: _handle_anything_else,
    Intent.HOW_WORKS: _handle_how_works,
    Intent.CONFUSED: _handle_confused,
    Intent.COMPLIMENT: _handle_compliment,
    Intent.APOLOGY: _handle_apology,
    Intent.INSULT: _handle_insult,
    Intent.QUOTE: _handle_quote,
    Intent.RIDDLE: _handle_riddle,
    Intent.RIDDLE_ANSWER: _handle_riddle_answer,
    Intent.STORY: _handle_story,
    Intent.RANDOM: _handle_random,
    Intent.FLIP: _handle_flip,
    Intent.ROLL: _handle_roll,
    Intent.REVERSE: _handle_reverse,
    Intent.COMPARE: _handle_compare,
    Intent.ANOTHER: _handle_another,
    Intent.WEATHER: _handle_weather,
    Intent.CHALLENGE: _handle_challenge,
    Intent.OPINION: _handle_opinion,
    Intent.COUNT: _handle_count,
    Intent.ENCOURAGE: _handle_encourage,
    Intent.WYR: _handle_wyr,
    Intent.ICEBREAKER: _handle_icebreaker,
    Intent.TONGUE_TWISTER: _handle_twister,
    Intent.PROVERB: _handle_proverb,
    Intent.PHILOSOPHY: _handle_philosophy,
    Intent.USELESS_FACT: _handle_useless_fact,
    Intent.EIGHT_BALL: _handle_eight_ball,
    Intent.RPS: _handle_rps,
    Intent.PRAISE_USER: _handle_praise_user,
    Intent.HAIKU: _handle_haiku,
    Intent.PALINDROME: _handle_palindrome,
    Intent.WORD_STATS: _handle_word_stats,
    Intent.ASCII: _handle_ascii,
    Intent.PICK: _handle_pick,
    Intent.ASK_CAPABILITY: _handle_capability,
    Intent.BOT_STATUS: _handle_bot_status,
    Intent.REPAIR: _handle_repair,
    Intent.UNKNOWN: _handle_unknown,
}
