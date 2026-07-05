"""Tests for protocol English chat pipeline."""

from autist_bot.parser import parse_message
from autist_bot.pipeline import ChatPipeline
from autist_bot.protocol import Intent


def test_greet_hi_how_are_you():
    p = parse_message("hi how are you?")
    assert p.intent == Intent.GREET
    assert p.slots.get("ask_status") is True


def test_greet_variants():
    for msg in ("hey", "hello there", "good morning", "what's up"):
        assert parse_message(msg).intent == Intent.GREET


def test_math_add():
    p = parse_message("what is 12 plus 7")
    assert p.intent == Intent.ADD
    assert p.slots["a"] == 12
    assert p.slots["b"] == 7


def test_math_word_numbers():
    p = parse_message("add twelve and seven")
    assert p.intent == Intent.ADD
    assert p.slots["a"] == 12
    assert p.slots["b"] == 7


def test_math_expression():
    p = parse_message("12+7")
    assert p.intent == Intent.ADD
    assert p.slots == {"a": 12, "b": 7}


def test_nest():
    p = parse_message("nest x depth 3")
    assert p.intent == Intent.NEST
    assert p.slots["depth"] == 3


def test_copy():
    p = parse_message("copy 10110")
    assert p.intent == Intent.COPY
    assert p.slots["payload"] == "10110"


def test_help():
    assert parse_message("help").intent == Intent.HELP
    assert parse_message("what can you do").intent == Intent.HELP


def test_bye():
    assert parse_message("bye").intent == Intent.BYE


def test_pipeline_greet():
    pipe = ChatPipeline()
    r = pipe.handle("hi how are you?", "test-session")
    assert "RESPONSE" in r.internal or "HELLO" in r.internal
    assert len(r.friendly) > 10
    assert r.intent == "GREET"


def test_pipeline_math():
    pipe = ChatPipeline()
    r = pipe.handle("what is 5 plus 9", "math-session")
    assert "14" in r.friendly
    assert r.intent == "ADD"


def test_pipeline_unknown():
    pipe = ChatPipeline()
    r = pipe.handle("quantum flux capacitor", "unk")
    assert r.intent in ("REPAIR", "UNKNOWN")


def test_greet_variety():
    pipe = ChatPipeline()
    replies = {pipe.handle("hi", "variety").friendly for _ in range(20)}
    assert len(replies) >= 2


def test_joke():
    p = parse_message("tell me a joke")
    assert p.intent == Intent.JOKE
    r = ChatPipeline().handle("tell me a joke", "joke-s")
    assert len(r.friendly) > 10


def test_fact():
    assert parse_message("tell me something interesting").intent == Intent.FACT


def test_anything_else():
    p = parse_message("can you help with anything else")
    assert p.intent == Intent.ANYTHING_ELSE


def test_mood_bored():
    assert parse_message("I'm bored").intent == Intent.MOOD


def test_divide():
    p = parse_message("what is 20 divided by 4")
    assert p.intent == Intent.DIVIDE
    r = ChatPipeline().handle("20 divided by 4", "div")
    assert "5" in r.friendly


def test_figure_out_math():
    p = parse_message("help me figure out what is 2 x 2")
    assert p.intent == Intent.MULTIPLY


def test_name_set():
    pipe = ChatPipeline()
    r = pipe.handle("my name is Scott", "name-s")
    assert r.intent == "NAME_SET"
    r2 = pipe.handle("what is my name", "name-s")
    assert "Scott" in r2.friendly


def test_time():
    r = ChatPipeline().handle("what time is it", "time-s")
    assert r.intent == "TIME"
    assert ":" in r.friendly


def test_thanks_after_task():
    pipe = ChatPipeline()
    pipe.handle("what is 2 plus 2", "thanks-s")
    r = pipe.handle("thanks", "thanks-s")
    assert r.intent == "THANKS"
    assert len(r.friendly) > 5


def test_quote():
    r = ChatPipeline().handle("tell me a quote", "quote-s")
    assert r.intent == "QUOTE"


def test_riddle_flow():
    pipe = ChatPipeline()
    r = pipe.handle("give me a riddle", "riddle-s")
    assert r.intent == "RIDDLE"
    r2 = pipe.handle("give up", "riddle-s")
    assert r2.intent == "RIDDLE_ANSWER"
    assert len(r2.friendly) > 3


def test_another_joke():
    pipe = ChatPipeline()
    pipe.handle("tell me a joke", "another-s")
    r = pipe.handle("another one", "another-s")
    assert r.intent == "JOKE"


def test_flip():
    r = ChatPipeline().handle("flip a coin", "flip-s")
    assert r.intent == "FLIP"
    assert "heads" in r.friendly.lower() or "tails" in r.friendly.lower()


def test_challenge():
    r = ChatPipeline().handle("give me a challenge", "chal-s")
    assert r.intent == "CHALLENGE"
    assert "?" in r.friendly or "=" in r.friendly


def test_encourage():
    r = ChatPipeline().handle("encourage me", "enc-s")
    assert r.intent == "ENCOURAGE"


def test_compare():
    r = ChatPipeline().handle("compare 42 and 17", "cmp-s")
    assert r.intent == "COMPARE"
    assert "42" in r.friendly


def test_reverse():
    r = ChatPipeline().handle("reverse hello", "rev-s")
    assert r.intent == "REVERSE"
    assert "olleh" in r.friendly


def test_can_you_code():
    r = ChatPipeline().handle("can you code", "code-s")
    assert r.intent == "ASK_CAPABILITY"
    assert "code" in r.friendly.lower() or "program" in r.friendly.lower()


def test_can_u_code():
    r = ChatPipeline().handle("can u code", "code-s2")
    assert r.intent == "ASK_CAPABILITY"


def test_what_are_you_doing():
    r = ChatPipeline().handle("what are you doing", "status-s")
    assert r.intent == "BOT_STATUS"
    assert len(r.friendly) > 20


def test_hybrid_unknown_repair():
    r = ChatPipeline().handle("quantum flux capacitor", "repair-s")
    assert r.intent in ("REPAIR", "UNKNOWN")
    assert len(r.friendly) > 20


def test_wyr():
    r = ChatPipeline().handle("would you rather", "wyr-s")
    assert r.intent == "WYR"
    assert " or " in r.friendly.lower()


def test_eight_ball():
    r = ChatPipeline().handle("magic 8 ball will it rain", "8-s")
    assert r.intent == "EIGHT_BALL"


def test_haiku():
    r = ChatPipeline().handle("write a haiku about code", "hai-s")
    assert r.intent == "HAIKU"


def test_palindrome():
    r = ChatPipeline().handle("is racecar a palindrome", "pal-s")
    assert r.intent == "PALINDROME"
    assert "palindrome" in r.friendly.lower()


def test_rps():
    r = ChatPipeline().handle("rock paper scissors", "rps-s")
    assert r.intent == "RPS"


def test_praise_user():
    r = ChatPipeline().handle("compliment me", "pr-s")
    assert r.intent == "PRAISE_USER"


def test_pick():
    r = ChatPipeline().handle("pick pizza or pasta", "pick-s")
    assert r.intent == "PICK"
