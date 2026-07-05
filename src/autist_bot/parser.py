"""Natural language → protocol intent parser (rule-based NLU)."""

from __future__ import annotations

import re

from autist_bot.protocol import Intent, ParsedMessage, Register

# Word → number mapping (0–99)
_ONES = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
    "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19,
}
_TENS = {
    "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50,
    "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90,
}

GREET_PATTERNS = [
    r"\b(hi|hello|hey|howdy|hiya|yo|sup|greetings)\b",
    r"\bgood\s+(morning|afternoon|evening|day)\b",
    r"\bwhat'?s\s+up\b",
]
STATUS_PATTERNS = [
    r"\bhow\s+are\s+you\b",
    r"\bhow\s+are\s+ya\b",
    r"\bhow'?s\s+it\s+going\b",
    r"\bhow\s+do\s+you\s+do\b",
    r"\bhow\s+you\s+doing\b",
    r"\bhow\s+have\s+you\s+been\b",
]
BYE_PATTERNS = [
    r"\b(bye|goodbye|see\s+ya|see\s+you|later|cya|farewell)\b",
    r"\bgood\s+night\b",
    r"\btake\s+care\b",
]
THANKS_PATTERNS = [
    r"\b(thanks|thank\s+you|thx|ty|appreciate)\b",
    r"\bthat'?s\s+helpful\b",
    r"\bnice\s+one\b",
]
HELP_PATTERNS = [
    r"\bhelp\b",
    r"\bwhat\s+can\s+you\s+do\b",
    r"\bwhat\s+do\s+you\s+do\b",
    r"\bcapabilit",
    r"\bcommands?\b",
    r"\bhow\s+do\s+i\s+use\b",
    r"\bshow\s+me\s+what\b",
]
WHO_PATTERNS = [
    r"\bwho\s+are\s+you\b",
    r"\bwhat\s+are\s+you\b(?!\s+(?:doing|up\s+to))",
    r"\bwhat'?s\s+your\s+name\b",
    r"\btell\s+me\s+about\s+yourself\b",
]
CONFIRM_PATTERNS = [
    r"^(yes|yeah|yep|yup|sure|ok|okay|correct|right|affirmative|indeed)\.?$",
    r"\bthat'?s\s+(right|correct)\b",
]
DENY_PATTERNS = [
    r"^(no|nope|nah|wrong|incorrect|negative)\.?$",
    r"\bthat'?s\s+wrong\b",
]
REPEAT_PATTERNS = [
    r"\b(repeat|again|say\s+that\s+again|what\s+was\s+that|one\s+more\s+time)\b",
    r"\bdo\s+that\s+again\b",
]
JOKE_PATTERNS = [
    r"\b(tell\s+me\s+a\s+joke|got\s+a\s+joke|make\s+me\s+laugh|say\s+something\s+funny)\b",
    r"^joke\.?$",
    r"\bjoke\s+please\b",
]
FACT_PATTERNS = [
    r"\b(tell\s+me\s+(?:a\s+)?(?:fun\s+)?fact|something\s+interesting|random\s+fact)\b",
    r"\b(trivia|did\s+you\s+know)\b",
    r"\bfun\s+fact\b",
]
TIP_PATTERNS = [
    r"\b(give\s+me\s+a\s+tip|suggest\s+something|what\s+should\s+i\s+(?:try|ask))\b",
    r"\bany\s+suggestions?\b",
]
ANYTHING_ELSE_PATTERNS = [
    r"\b(anything\s+else|what\s+else|something\s+else)\b",
    r"\b(help\s+with\s+anything\s+else|do\s+anything\s+else|can\s+you\s+do\s+more)\b",
    r"\bwhat\s+else\s+can\s+you\b",
    r"\bmore\s+things\s+you\s+can\b",
]
HOW_WORKS_PATTERNS = [
    r"\bhow\s+do\s+you\s+work\b",
    r"\bhow\s+are\s+you\s+(?:built|made)\b",
    r"\bhow\s+does\s+this\s+work\b",
    r"\bexplain\s+(?:yourself|how\s+you\s+work)\b",
]
CONFUSED_PATTERNS = [
    r"\b(i\s+don'?t\s+understand|don'?t\s+get\s+it|what\s+do\s+you\s+mean)\b",
    r"^(huh|what)\??$",
    r"\bi'?m\s+confused\b",
    r"\bthat\s+confuses\s+me\b",
]
COMPLIMENT_PATTERNS = [
    r"\b(that'?s\s+(?:cool|awesome|great|nice|amazing|impressive)|nice\s+one|well\s+done)\b",
    r"\b(you'?re\s+(?:cool|awesome|great|smart|helpful)|good\s+job|clever)\b",
    r"^(cool|nice|awesome|great|wow|neat)\.?!?$",
]
MOOD_PATTERNS = {
    "bored": [r"\b(i'?m|i\s+am)\s+bored\b", r"\bso\s+bored\b"],
    "tired": [r"\b(i'?m|i\s+am)\s+tired\b", r"\bso\s+tired\b", r"\bexhausted\b"],
    "sad": [r"\b(i'?m|i\s+am)\s+sad\b", r"\bfeeling\s+(?:sad|down|low)\b", r"\brough\s+day\b"],
    "happy": [r"\b(i'?m|i\s+am)\s+happy\b", r"\bfeeling\s+good\b", r"\bgreat\s+mood\b"],
    "stressed": [r"\b(i'?m|i\s+am)\s+stressed\b", r"\bso\s+stressed\b", r"\boverwhelmed\b"],
    "excited": [r"\b(i'?m|i\s+am)\s+excited\b", r"\bhyped\b", r"\bpumped\b"],
    "lonely": [r"\b(i'?m|i\s+am)\s+lonely\b", r"\bfeel(?:ing)?\s+alone\b"],
    "angry": [r"\b(i'?m|i\s+am)\s+angry\b", r"\bso\s+mad\b", r"\bfrustrated\b", r"\bannoyed\b"],
    "nervous": [r"\b(i'?m|i\s+am)\s+nervous\b", r"\banxious\b", r"\bworried\b"],
}
APOLOGY_PATTERNS = [
    r"\b(sorry|my\s+bad|my\s+mistake|apologize|apologies)\b",
    r"\bdidn'?t\s+mean\s+(?:that|to)\b",
]
INSULT_PATTERNS = [
    r"\b(you'?re\s+(?:stupid|dumb|useless|trash|garbage|bad))\b",
    r"\b(this\s+(?:is\s+)?(?:stupid|dumb|useless))\b",
    r"\b(worst\s+bot|terrible\s+bot)\b",
]
TIME_PATTERNS = [
    r"\bwhat\s+time\s+is\s+it\b",
    r"\bwhat'?s\s+the\s+time\b",
    r"\bwhat\s+day\s+is\s+(?:it|today)\b",
    r"\bwhat'?s\s+the\s+date\b",
    r"\bcurrent\s+time\b",
]
LIST_VARS_PATTERNS = [
    r"\b(list|show)\s+(?:my\s+)?(?:vars?|variables)\b",
    r"\bwhat\s+variables\b",
    r"\bstored\s+variables\b",
]
NAME_SET_PATTERNS = [
    r"\b(?:my\s+name\s+is|call\s+me|i'?m)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)\b",
    r"\b(?:my\s+name\s+is|call\s+me)\s+([a-z]+(?:\s+[a-z]+)?)\b",
]
NAME_GET_PATTERNS = [
    r"\bwhat(?:'?s|\s+is)\s+my\s+name\b",
    r"\bdo\s+you\s+know\s+my\s+name\b",
    r"\bwho\s+am\s+i\b",
]
QUOTE_PATTERNS = [
    r"\b(tell\s+me\s+a\s+quote|inspirational\s+quote|quote\s+of\s+the\s+day)\b",
    r"\bshare\s+a\s+quote\b",
    r"^quote\.?$",
]
RIDDLE_PATTERNS = [
    r"\b(give\s+me\s+a\s+riddle|riddle\s+me|riddle\s+please)\b",
    r"^riddle\.?$",
    r"\bbrain\s+teaser\b",
]
RIDDLE_ANSWER_PATTERNS = [
    r"\b(what'?s\s+the\s+answer|tell\s+me\s+the\s+answer|give\s+up|i\s+give\s+up|reveal)\b",
    r"\banswer\s+please\b",
]
STORY_PATTERNS = [
    r"\b(tell\s+me\s+a\s+story|short\s+story|micro\s+story|story\s+time)\b",
]
ANOTHER_PATTERNS = [
    r"\b(another\s+one|one\s+more|more\s+please|hit\s+me\s+again|again\s+please)\b",
    r"\b(another\s+(?:joke|fact|riddle|quote|story))\b",
    r"\bthat\s+was\s+(?:funny|good|great|cool)\b",
]
RANDOM_PATTERNS = [
    r"\b(random\s+number|pick\s+a\s+number|number\s+between)\b",
    r"\bgive\s+me\s+a\s+random\b",
]
FLIP_PATTERNS = [r"\b(flip\s+a\s+coin|coin\s+flip|heads\s+or\s+tails)\b"]
ROLL_PATTERNS = [r"\b(roll\s+(?:a\s+)?(?:die|dice)|roll\s+\d+)\b"]
REVERSE_PATTERNS = [r"\b(reverse|backwards|flip)\s+(?:the\s+(?:word|string|text)\s+)?(.+)$", r"^reverse\s+(.+)$"]
COMPARE_PATTERNS = [
    r"\b(which\s+is\s+(?:bigger|larger|greater)|compare)\b",
    r"\b(bigger|larger|greater)\s+(?:of|between)\b",
]
WEATHER_PATTERNS = [
    r"\b(weather|rain(?:ing)?|sunny|temperature|forecast)\b",
    r"\bhow(?:'?s|\s+is)\s+the\s+weather\b",
    r"\bcold\s+outside\b",
]
CHALLENGE_PATTERNS = [
    r"\b(give\s+me\s+a\s+challenge|math\s+challenge|brain\s+teaser|test\s+me)\b",
    r"\bchallenge\s+me\b",
]
OPINION_PATTERNS = [
    r"\bwhat\s+do\s+you\s+think\s+(?:about|of)\s+(.+?)\??$",
    r"\byour\s+(?:opinion|thoughts)\s+on\s+(.+?)\??$",
    r"\bdo\s+you\s+like\s+(.+?)\??$",
]
COUNT_PATTERNS = [r"\bcount\s+(?:to|up\s+to)\s+(\d+)\b", r"\bcount\s+(\d+)\s+(?:to|through)\s+(\d+)\b"]
ENCOURAGE_PATTERNS = [
    r"\b(encourage\s+me|pep\s+talk|i\s+need\s+encouragement|motivate\s+me)\b",
    r"\bi\s+can'?t\s+do\s+this\b",
]
WYR_PATTERNS = [r"\bwould\s+you\s+rather\b", r"\bwyr\b"]
ICEBREAKER_PATTERNS = [
    r"\b(icebreaker|ice\s+breaker|break\s+the\s+ice)\b",
    r"\bconversation\s+starter\b",
    r"\bask\s+me\s+something\s+(?:fun|interesting)\b",
]
TONGUE_TWISTER_PATTERNS = [r"\btongue\s+twister\b", r"\bsay\s+something\s+hard\b"]
PROVERB_PATTERNS = [r"\b(tell\s+me\s+a\s+)?proverb\b", r"\bwords\s+of\s+wisdom\b"]
PHILOSOPHY_PATTERNS = [
    r"\b(philosophy|philosophical\s+(?:thought|question))\b",
    r"\bdeep\s+thought\b",
    r"\bmeaning\s+of\s+life\b",
]
USELESS_FACT_PATTERNS = [r"\buseless\s+fact\b"]
EIGHT_BALL_PATTERNS = [
    r"\b(magic\s+8\s*ball|magic\s+eight\s+ball|8\s*ball|eight\s+ball)\b",
]
RPS_PATTERNS = [
    r"\b(rock\s+paper\s+scissors|rps)\b",
    r"\b(i\s+(?:pick|choose|play))\s+(rock|paper|scissors)\b",
    r"^(rock|paper|scissors)\.?$",
]
PRAISE_USER_PATTERNS = [
    r"\b(compliment\s+me|say\s+something\s+nice(?:\s+about\s+me)?)\b",
    r"\bmake\s+me\s+feel\s+better\b",
    r"\bdo\s+i\s+seem\s+(?:ok|okay|alright)\b",
]
HAIKU_PATTERNS = [
    r"\b(write|make|give\s+me)\s+(?:a\s+)?haiku\b",
    r"\bhaiku\s+about\s+(.+)$",
]
PALINDROME_PATTERNS = [
    r"\b(is\s+(\S+)\s+a\s+palindrome)\b",
    r"\b(palindrome\s+check|check\s+(?:if\s+)?palindrome)\s+(.+)$",
    r"\b(is\s+(.+)\s+palindrome)\b",
]
WORD_STATS_PATTERNS = [
    r"\bhow\s+many\s+letters\s+(?:in|does)\s+(.+?)(?:\s+have)?\??$",
    r"\blength\s+of\s+(?:the\s+)?word\s+(.+?)\??$",
    r"\bhow\s+long\s+is\s+(?:the\s+word\s+)?(.+?)\??$",
]
ASCII_PATTERNS = [
    r"\b(show|draw)\s+ascii\s+(cat|bot|heart|smile)\b",
    r"\bascii\s+(cat|bot|heart|smile)\b",
]
PICK_PATTERNS = [
    r"\b(pick|choose)\s+(?:between\s+)?(.+?)\s+or\s+(.+?)\??$",
    r"\bwhich\s+should\s+i\s+(?:pick|choose)\s*[:\-]?\s*(.+?)\s+or\s+(.+?)\??$",
]

FORMAL_MARKERS = [r"\bsir\b", r"\bmadam\b", r"\bplease\b", r"\bkindly\b", r"\bgood\s+(morning|afternoon|evening)\b"]
CASUAL_MARKERS = [r"\byo\b", r"\bsup\b", r"\bhey\b", r"\bwhat'?s\s+up\b", r"\blol\b", r"\bthx\b"]


def _word_to_num(word: str) -> int | None:
    word = word.lower().strip()
    if word in _ONES:
        return _ONES[word]
    if word in _TENS:
        return _TENS[word]
    for tens, val in _TENS.items():
        if word.startswith(tens):
            rest = word[len(tens):].strip("- ")
            if rest in _ONES and _ONES[rest] > 0:
                return val + _ONES[rest]
    return None


def _extract_numbers(text: str) -> list[int]:
    """Extract all numbers from text (digits and word forms)."""
    numbers: list[int] = []
    lower = text.lower()

    for m in re.finditer(r"\b(\d+)\b", lower):
        numbers.append(int(m.group(1)))

    tokens = re.findall(r"[a-z]+", lower)
    i = 0
    while i < len(tokens):
        combined = tokens[i]
        if i + 1 < len(tokens):
            pair = f"{tokens[i]}-{tokens[i + 1]}"
            val = _word_to_num(pair)
            if val is not None:
                numbers.append(val)
                i += 2
                continue
        val = _word_to_num(combined)
        if val is not None:
            numbers.append(val)
        i += 1

    return numbers


def _detect_register(text: str) -> Register:
    lower = text.lower()
    formal = any(re.search(p, lower) for p in FORMAL_MARKERS)
    casual = any(re.search(p, lower) for p in CASUAL_MARKERS)
    if formal and not casual:
        return Register.FORMAL
    if casual and not formal:
        return Register.CASUAL
    return Register.NEUTRAL


def _matches_any(text: str, patterns: list[str]) -> bool:
    lower = text.lower()
    return any(re.search(p, lower) for p in patterns)


def _parse_math(text: str) -> ParsedMessage | None:
    lower = text.lower()

    # Direct expression: 12+7, 12 / 3, etc.
    expr = re.search(
        r"(\d+)\s*([+\-*/×x÷/])\s*(\d+)",
        lower,
    )
    if expr:
        a, op_raw, b = int(expr.group(1)), expr.group(2), int(expr.group(3))
        op_map = {"+": Intent.ADD, "-": Intent.SUBTRACT, "*": Intent.MULTIPLY, "/": Intent.DIVIDE, "÷": Intent.DIVIDE}
        op = op_map.get(op_raw)
        if op_raw in ("×", "x") and not re.search(r"\bnest\b", lower):
            op = Intent.MULTIPLY
        if op:
            return ParsedMessage(intent=op, slots={"a": a, "b": b}, raw=text)

    numbers = _extract_numbers(text)
    if len(numbers) >= 2:
        if re.search(r"\b(plus|add|sum|added|addition|\+)\b", lower):
            return ParsedMessage(intent=Intent.ADD, slots={"a": numbers[0], "b": numbers[1]}, raw=text)
        if re.search(r"\b(minus|subtract|difference|less|take\s+away|-)\b", lower):
            return ParsedMessage(intent=Intent.SUBTRACT, slots={"a": numbers[0], "b": numbers[1]}, raw=text)
        if re.search(r"\b(divided\s+by|divide|division|over|/|÷)\b", lower):
            return ParsedMessage(intent=Intent.DIVIDE, slots={"a": numbers[0], "b": numbers[1]}, raw=text)
        if re.search(r"\b(times|multiply|multiplied|product|\*|×|x)\b", lower):
            if not re.search(r"\bnest\b", lower):
                return ParsedMessage(intent=Intent.MULTIPLY, slots={"a": numbers[0], "b": numbers[1]}, raw=text)

    if re.search(r"\bwhat\s+is\b", lower) and len(numbers) >= 2:
        if "+" in text or "plus" in lower:
            return ParsedMessage(intent=Intent.ADD, slots={"a": numbers[0], "b": numbers[1]}, raw=text)
        if "-" in text or "minus" in lower:
            return ParsedMessage(intent=Intent.SUBTRACT, slots={"a": numbers[0], "b": numbers[1]}, raw=text)
        if re.search(r"\b(divided|divide|/)\b", lower):
            return ParsedMessage(intent=Intent.DIVIDE, slots={"a": numbers[0], "b": numbers[1]}, raw=text)
        if re.search(r"\b(times|multiply|x)\b", lower) or re.search(r"\d\s*x\s*\d", lower):
            return ParsedMessage(intent=Intent.MULTIPLY, slots={"a": numbers[0], "b": numbers[1]}, raw=text)

    if len(numbers) >= 2 and re.search(
        r"\b(calculate|compute|solve|figure\s+out|work\s+out|help\s+me\s+(?:with|figure))\b",
        lower,
    ):
        if re.search(r"\b(divide|divided|/)\b", lower):
            return ParsedMessage(intent=Intent.DIVIDE, slots={"a": numbers[0], "b": numbers[1]}, raw=text)
        if re.search(r"\b(times|multiply|x)\b", lower):
            return ParsedMessage(intent=Intent.MULTIPLY, slots={"a": numbers[0], "b": numbers[1]}, raw=text)
        if re.search(r"\b(minus|subtract)\b", lower):
            return ParsedMessage(intent=Intent.SUBTRACT, slots={"a": numbers[0], "b": numbers[1]}, raw=text)
        return ParsedMessage(intent=Intent.ADD, slots={"a": numbers[0], "b": numbers[1]}, raw=text)

    return None


def _parse_nest(text: str) -> ParsedMessage | None:
    lower = text.lower()
    if not re.search(r"\b(nest|bracket|paren|parenthes|wrap|depth|nested)\b", lower):
        return None

    depth = None
    dm = re.search(r"(?:depth|level|deep)\s*(\d+)", lower)
    if dm:
        depth = int(dm.group(1))
    else:
        nums = _extract_numbers(text)
        if nums:
            depth = nums[0]

    inner = "x"
    im = re.search(r"(?:inner|content|with|around)\s+([a-z]+)", lower)
    if im:
        inner = im.group(1)
    elif re.search(r"\bx\b", lower):
        inner = "x"

    if depth is None:
        depth = 3

    depth = max(1, min(depth, 12))
    return ParsedMessage(intent=Intent.NEST, slots={"depth": depth, "inner": inner}, raw=text)


def _parse_copy(text: str) -> ParsedMessage | None:
    lower = text.lower()
    if not re.search(r"\b(copy|echo|repeat\s+back|mirror)\b", lower):
        return None

    binary = re.search(r"\b([01]{4,16})\b", text)
    if binary:
        return ParsedMessage(intent=Intent.COPY, slots={"payload": binary.group(1)}, raw=text)

    quoted = re.search(r'["\']([^"\']+)["\']', text)
    if quoted:
        return ParsedMessage(intent=Intent.COPY, slots={"payload": quoted.group(1)}, raw=text)

    after = re.search(r"\b(?:copy|echo)\s+(\S+)", lower)
    if after:
        return ParsedMessage(intent=Intent.COPY, slots={"payload": after.group(1)}, raw=text)

    return None


def _parse_seq(text: str) -> ParsedMessage | None:
    lower = text.lower()
    if not re.search(r"\b(sequence|seq|series|count|progression)\b", lower):
        return None

    nums = _extract_numbers(text)
    start = nums[0] if nums else 0
    step = nums[1] if len(nums) > 1 else 1
    length = nums[2] if len(nums) > 2 else 6
    length = max(3, min(length, 12))
    return ParsedMessage(intent=Intent.SEQ, slots={"start": start, "step": step, "length": length}, raw=text)


def _parse_var(text: str) -> ParsedMessage | None:
    lower = text.lower()

    get_m = re.search(r"(?:what\s+is|show|get|value\s+of)\s+(?:var|variable)\s+([a-z]{1,12})", lower)
    if get_m:
        return ParsedMessage(intent=Intent.VAR_GET, slots={"name": get_m.group(1)}, raw=text)

    set_m = re.search(
        r"(?:set|store|var|variable)\s+([a-z]{1,12})\s*(?:=|to)\s*(\d+|[a-z]+)",
        lower,
    )
    if set_m:
        name = set_m.group(1)
        val_raw = set_m.group(2)
        val = int(val_raw) if val_raw.isdigit() else _word_to_num(val_raw)
        if val is not None:
            return ParsedMessage(intent=Intent.VAR_SET, slots={"name": name, "value": val}, raw=text)

    return None


def _parse_name_set(text: str) -> ParsedMessage | None:
    for pattern in NAME_SET_PATTERNS:
        m = re.search(pattern, text, re.IGNORECASE)
        if m:
            name = m.group(1).strip().title()
            if name.lower() not in ("bored", "tired", "sad", "happy", "stressed", "sorry"):
                return ParsedMessage(intent=Intent.NAME_SET, slots={"name": name}, raw=text)
    return None


def _parse_mood(text: str) -> ParsedMessage | None:
    lower = text.lower()
    for mood, patterns in MOOD_PATTERNS.items():
        if any(re.search(p, lower) for p in patterns):
            return ParsedMessage(intent=Intent.MOOD, slots={"mood": mood}, raw=text)
    return None


def _parse_reverse(text: str) -> ParsedMessage | None:
    lower = text.lower()
    if not re.search(r"\breverse\b", lower) and "backwards" not in lower:
        return None
    m = re.search(r"\b(?:reverse|backwards)\s+(?:the\s+(?:word|text|string)\s+)?(.+)$", lower)
    if m:
        payload = m.group(1).strip().strip("?.!")
        if payload and payload not in ("it", "that", "this"):
            return ParsedMessage(intent=Intent.REVERSE, slots={"text": payload}, raw=text)
    return None


def _parse_compare(text: str) -> ParsedMessage | None:
    lower = text.lower()
    if not re.search(r"\b(compare|bigger|larger|greater|which\s+is)\b", lower):
        return None
    nums = _extract_numbers(text)
    if len(nums) >= 2:
        return ParsedMessage(intent=Intent.COMPARE, slots={"a": nums[0], "b": nums[1]}, raw=text)
    return None


def _parse_random(text: str) -> ParsedMessage | None:
    if not _matches_any(text, RANDOM_PATTERNS):
        return None
    nums = _extract_numbers(text)
    lo, hi = 1, 100
    if len(nums) >= 2:
        lo, hi = min(nums[0], nums[1]), max(nums[0], nums[1])
    elif len(nums) == 1:
        hi = nums[0]
    return ParsedMessage(intent=Intent.RANDOM, slots={"lo": lo, "hi": hi}, raw=text)


def _parse_count(text: str) -> ParsedMessage | None:
    lower = text.lower()
    m = re.search(r"\bcount\s+(?:to|up\s+to)\s+(\d+)\b", lower)
    if m:
        n = min(int(m.group(1)), 50)
        return ParsedMessage(intent=Intent.COUNT, slots={"start": 1, "end": n}, raw=text)
    m2 = re.search(r"\bcount\s+(\d+)\s+(?:to|through)\s+(\d+)\b", lower)
    if m2:
        a, b = int(m2.group(1)), int(m2.group(2))
        return ParsedMessage(intent=Intent.COUNT, slots={"start": a, "end": min(b, a + 50)}, raw=text)
    return None


def _parse_opinion(text: str) -> ParsedMessage | None:
    for pattern in OPINION_PATTERNS:
        m = re.search(pattern, text, re.IGNORECASE)
        if m:
            topic = m.group(1).strip().strip("?.!")
            if len(topic) > 1:
                return ParsedMessage(intent=Intent.OPINION, slots={"topic": topic}, raw=text)
    return None


def _parse_another(text: str) -> ParsedMessage | None:
    lower = text.lower()
    if not _matches_any(text, ANOTHER_PATTERNS):
        return None
    kind = "auto"
    for k in ("joke", "fact", "riddle", "quote", "story", "proverb", "haiku", "wyr"):
        if k in lower:
            kind = k
            break
    if "funny" in lower or "that was good" in lower:
        kind = "joke"
    return ParsedMessage(intent=Intent.ANOTHER, slots={"kind": kind}, raw=text)


def _parse_rps(text: str) -> ParsedMessage | None:
    lower = text.lower().strip()
    if not _matches_any(text, RPS_PATTERNS):
        return None
    m = re.search(r"\b(rock|paper|scissors)\b", lower)
    user = m.group(1) if m else None
    return ParsedMessage(intent=Intent.RPS, slots={"user": user}, raw=text)


def _parse_palindrome(text: str) -> ParsedMessage | None:
    lower = text.lower()
    if "palindrome" not in lower:
        return None
    m = re.search(r"\bis\s+([a-z0-9]+)\s+a?\s*palindrome", lower)
    if m:
        return ParsedMessage(intent=Intent.PALINDROME, slots={"word": m.group(1)}, raw=text)
    m2 = re.search(r"(?:check|palindrome)\s+([a-z0-9]+)", lower)
    if m2:
        return ParsedMessage(intent=Intent.PALINDROME, slots={"word": m2.group(1)}, raw=text)
    return None


def _parse_word_stats(text: str) -> ParsedMessage | None:
    for pattern in WORD_STATS_PATTERNS:
        m = re.search(pattern, text, re.IGNORECASE)
        if m:
            word = m.group(1).strip().strip("?.!")
            if word:
                return ParsedMessage(intent=Intent.WORD_STATS, slots={"word": word}, raw=text)
    return None


def _parse_pick(text: str) -> ParsedMessage | None:
    for pattern in PICK_PATTERNS:
        m = re.search(pattern, text, re.IGNORECASE)
        if m:
            a = m.group(1).strip().strip("?.!")
            b = m.group(2).strip().strip("?.!")
            if a and b:
                return ParsedMessage(intent=Intent.PICK, slots={"a": a, "b": b}, raw=text)
    return None


def _parse_haiku(text: str) -> ParsedMessage | None:
    if not _matches_any(text, HAIKU_PATTERNS):
        return None
    m = re.search(r"haiku\s+about\s+(.+)$", text, re.IGNORECASE)
    subject = m.group(1).strip().strip("?.!") if m else None
    return ParsedMessage(intent=Intent.HAIKU, slots={"subject": subject or ""}, raw=text)


def _parse_eight_ball(text: str) -> ParsedMessage | None:
    if not _matches_any(text, EIGHT_BALL_PATTERNS):
        return None
    lower = text.lower()
    question = re.sub(r".*?(?:8\s*ball|eight\s+ball|magic\s+8\s*ball)\s*", "", lower, flags=re.I).strip("?.! ")
    return ParsedMessage(intent=Intent.EIGHT_BALL, slots={"question": question or "..."}, raw=text)


def parse_message(text: str) -> ParsedMessage:
    """Parse user text into a protocol intent with slots."""
    text = text.strip()
    if not text:
        return ParsedMessage(intent=Intent.UNKNOWN, raw=text, confidence=0.0)

    register = _detect_register(text)

    # Task intents first (more specific)
    for parser in (
        _parse_math,
        _parse_nest,
        _parse_copy,
        _parse_seq,
        _parse_var,
        _parse_compare,
        _parse_reverse,
        _parse_random,
        _parse_count,
        _parse_palindrome,
        _parse_word_stats,
        _parse_pick,
        _parse_rps,
    ):
        result = parser(text)
        if result:
            result.register = register
            return result

    # Social / meta intents (specific before general)
    if _matches_any(text, REPEAT_PATTERNS):
        return ParsedMessage(intent=Intent.REPEAT, register=register, raw=text)

    another = _parse_another(text)
    if another:
        another.register = register
        return another

    if _matches_any(text, RIDDLE_ANSWER_PATTERNS):
        return ParsedMessage(intent=Intent.RIDDLE_ANSWER, register=register, raw=text)

    if _matches_any(text, JOKE_PATTERNS):
        return ParsedMessage(intent=Intent.JOKE, register=register, raw=text)

    if _matches_any(text, FACT_PATTERNS):
        return ParsedMessage(intent=Intent.FACT, register=register, raw=text)

    if _matches_any(text, QUOTE_PATTERNS):
        return ParsedMessage(intent=Intent.QUOTE, register=register, raw=text)

    if _matches_any(text, RIDDLE_PATTERNS):
        return ParsedMessage(intent=Intent.RIDDLE, register=register, raw=text)

    if _matches_any(text, STORY_PATTERNS):
        return ParsedMessage(intent=Intent.STORY, register=register, raw=text)

    if _matches_any(text, CHALLENGE_PATTERNS):
        return ParsedMessage(intent=Intent.CHALLENGE, register=register, raw=text)

    if _matches_any(text, ENCOURAGE_PATTERNS):
        return ParsedMessage(intent=Intent.ENCOURAGE, register=register, raw=text)

    haiku = _parse_haiku(text)
    if haiku:
        haiku.register = register
        return haiku

    eight = _parse_eight_ball(text)
    if eight:
        eight.register = register
        return eight

    if _matches_any(text, WYR_PATTERNS):
        return ParsedMessage(intent=Intent.WYR, register=register, raw=text)

    if _matches_any(text, ICEBREAKER_PATTERNS):
        return ParsedMessage(intent=Intent.ICEBREAKER, register=register, raw=text)

    if _matches_any(text, TONGUE_TWISTER_PATTERNS):
        return ParsedMessage(intent=Intent.TONGUE_TWISTER, register=register, raw=text)

    if _matches_any(text, PROVERB_PATTERNS):
        return ParsedMessage(intent=Intent.PROVERB, register=register, raw=text)

    if _matches_any(text, PHILOSOPHY_PATTERNS):
        return ParsedMessage(intent=Intent.PHILOSOPHY, register=register, raw=text)

    if _matches_any(text, USELESS_FACT_PATTERNS):
        return ParsedMessage(intent=Intent.USELESS_FACT, register=register, raw=text)

    if _matches_any(text, PRAISE_USER_PATTERNS):
        return ParsedMessage(intent=Intent.PRAISE_USER, register=register, raw=text)

    if _matches_any(text, ASCII_PATTERNS):
        m = re.search(r"(cat|bot|heart|smile)", text, re.I)
        art = m.group(1).lower() if m else "bot"
        return ParsedMessage(intent=Intent.ASCII, slots={"name": art}, register=register, raw=text)

    if _matches_any(text, FLIP_PATTERNS):
        return ParsedMessage(intent=Intent.FLIP, register=register, raw=text)

    if _matches_any(text, ROLL_PATTERNS):
        return ParsedMessage(intent=Intent.ROLL, register=register, raw=text)

    opinion = _parse_opinion(text)
    if opinion:
        opinion.register = register
        return opinion

    if _matches_any(text, WEATHER_PATTERNS):
        return ParsedMessage(intent=Intent.WEATHER, register=register, raw=text)

    if _matches_any(text, TIP_PATTERNS):
        return ParsedMessage(intent=Intent.TIP, register=register, raw=text)

    if _matches_any(text, TIME_PATTERNS):
        return ParsedMessage(intent=Intent.TIME, register=register, raw=text)

    if _matches_any(text, LIST_VARS_PATTERNS):
        return ParsedMessage(intent=Intent.LIST_VARS, register=register, raw=text)

    name_set = _parse_name_set(text)
    if name_set:
        name_set.register = register
        return name_set

    if _matches_any(text, NAME_GET_PATTERNS):
        return ParsedMessage(intent=Intent.NAME_GET, register=register, raw=text)

    if _matches_any(text, HOW_WORKS_PATTERNS):
        return ParsedMessage(intent=Intent.HOW_WORKS, register=register, raw=text)

    if _matches_any(text, ANYTHING_ELSE_PATTERNS):
        return ParsedMessage(intent=Intent.ANYTHING_ELSE, register=register, raw=text)

    mood = _parse_mood(text)
    if mood:
        mood.register = register
        return mood

    if _matches_any(text, CONFUSED_PATTERNS):
        return ParsedMessage(intent=Intent.CONFUSED, register=register, raw=text)

    if _matches_any(text, INSULT_PATTERNS):
        return ParsedMessage(intent=Intent.INSULT, register=register, raw=text)

    if _matches_any(text, CONFIRM_PATTERNS):
        return ParsedMessage(intent=Intent.CONFIRM, register=register, raw=text)

    if _matches_any(text, DENY_PATTERNS):
        return ParsedMessage(intent=Intent.DENY, register=register, raw=text)

    if _matches_any(text, BYE_PATTERNS):
        return ParsedMessage(intent=Intent.BYE, register=register, raw=text)

    if _matches_any(text, APOLOGY_PATTERNS):
        return ParsedMessage(intent=Intent.APOLOGY, register=register, raw=text)

    if _matches_any(text, THANKS_PATTERNS):
        return ParsedMessage(intent=Intent.THANKS, register=register, raw=text)

    if _matches_any(text, COMPLIMENT_PATTERNS):
        return ParsedMessage(intent=Intent.COMPLIMENT, register=register, raw=text)

    from autist_bot.semantic import BOT_STATUS_PATTERNS

    if _matches_any(text, BOT_STATUS_PATTERNS):
        return ParsedMessage(intent=Intent.BOT_STATUS, register=register, raw=text)

    if _matches_any(text, WHO_PATTERNS):
        return ParsedMessage(intent=Intent.WHO, register=register, raw=text)

    if _matches_any(text, HELP_PATTERNS):
        return ParsedMessage(intent=Intent.HELP, register=register, raw=text)

    ask_status = _matches_any(text, STATUS_PATTERNS)
    if _matches_any(text, GREET_PATTERNS) or ask_status:
        return ParsedMessage(
            intent=Intent.GREET,
            slots={"ask_status": ask_status},
            register=register,
            raw=text,
        )

    # Bare math-ish fallback: two numbers alone
    nums = _extract_numbers(text)
    if len(nums) >= 2 and re.search(r"[+\-*/]", text):
        return ParsedMessage(intent=Intent.ADD, slots={"a": nums[0], "b": nums[1]}, register=register, raw=text)

    return ParsedMessage(intent=Intent.UNKNOWN, register=register, raw=text, confidence=0.3)
