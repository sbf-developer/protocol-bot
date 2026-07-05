"""Additional conversation catalog — wave 3."""

from __future__ import annotations

from autist_bot.protocol import Register

JOKES_WAVE3: list[str] = [
    "Why did the developer get stuck in the shower? They couldn't find the exit condition.",
    "What's a computer's favorite snack? Microchips.",
    "Why did the API break up with the frontend? Too many bad requests.",
    "I asked the library if they had books on paranoia. They whispered: `They're right behind you.`",
    "Why don't eggs tell jokes? They'd crack each other up.",
    "What do you call a bear with no teeth? A gummy bear.",
    "Why did the bicycle fall over? It was two-tired.",
    "What did the ocean say to the beach? Nothing — it just waved.",
    "Why can't your nose be 12 inches long? Then it would be a foot.",
    "What do you call a can opener that doesn't work? A can't opener.",
]

FUN_FACTS_WAVE3: list[str] = [
    "A group of pandas is called an embarrassment.",
    "The heart of a shrimp is located in its head.",
    "Slugs have four noses.",
    "It's impossible to hum while holding your nose. (You just tried.)",
    "The average person walks about 70,000 miles in a lifetime — roughly 3 times around Earth.",
    "Glass balls bounce higher than rubber ones — if dropped from the same height.",
    "The inventor of the frisbee was turned into a frisbee after he died — his ashes were molded into one.",
    "A single strand of spaghetti is called a spaghetto.",
    "The Twitter bird's official name is Larry.",
    "Cows moo with regional accents.",
]

USELESS_FACTS: list[str] = [
    "Useless fact: A goldfish attention span myth is overstated — but this fact won't help you at all.",
    "Useless fact: The `#` symbol is technically called an octothorpe. You're welcome for nothing.",
    "Useless fact: Hot dogs and hot dog buns aren't sold in matching pack sizes — by design, probably chaos.",
    "Useless fact: You can't lick your elbow. (Most people just tried.)",
    "Useless fact: The word 'sleep' is typed with only one hand on a QWERTY keyboard.",
    "Useless fact: Bubble wrap was originally invented as wallpaper.",
    "Useless fact: There are more fake flamingos on Earth than real ones.",
    "Useless fact: A bolt of lightning is five times hotter than the sun's surface.",
    "Useless fact: The unicorn is Scotland's national animal. Still useless, still true.",
    "Useless fact: Peanuts aren't nuts. Neither are walnuts. Botany is chaos.",
]

WOULD_YOU_RATHER: list[dict[str, str]] = [
    {"a": "always speak your thoughts out loud", "b": "never speak again"},
    {"a": "have perfect memory", "b": "be able to forget anything on command"},
    {"a": "live without music", "b": "live without movies"},
    {"a": "know how you die", "b": "know when you die"},
    {"a": "be able to talk to animals", "b": "speak every human language fluently"},
    {"a": "never use social media again", "b": "never watch TV or movies again"},
    {"a": "always be 10 minutes late", "b": "always be 20 minutes early"},
    {"a": "have unlimited free coffee", "b": "have unlimited free books"},
    {"a": "explore deep space", "b": "explore the deep ocean"},
    {"a": "be famous for something embarrassing", "b": "never be famous at all"},
    {"a": "only eat sweet food", "b": "only eat savory food"},
    {"a": "have a rewind button for life", "b": "have a pause button for life"},
]

ICEBREAKERS: list[str] = [
    "If you could have dinner with anyone from history, who would it be?",
    "What's a skill you've always wanted to learn?",
    "Beach vacation or mountain cabin — which wins?",
    "What's the best advice you've ever received?",
    "If your life had a theme song, what would it be?",
    "What's something small that made you happy recently?",
    "Coffee or tea — and how strong?",
    "What's a movie you could watch on repeat?",
    "If you won a free hour today, how would you spend it?",
    "What's a food you didn't like as a kid but love now?",
]

TONGUE_TWISTERS: list[str] = [
    "She sells seashells by the seashore.",
    "Unique New York, unique New York.",
    "Red lorry, yellow lorry.",
    "How much wood would a woodchuck chuck if a woodchuck could chuck wood?",
    "Peter Piper picked a peck of pickled peppers.",
    "Fuzzy Wuzzy was a bear. Fuzzy Wuzzy had no hair.",
    "Six slippery snails slid slowly seaward.",
    "Can you can a can as a canner can can a can?",
]

PROVERBS: list[str] = [
    "A journey of a thousand miles begins with a single step.",
    "The best time to plant a tree was twenty years ago. The second best time is now.",
    "You miss 100% of the shots you don't take.",
    "Slow and steady wins the race.",
    "Measure twice, cut once.",
    "When one door closes, another opens.",
    "Actions speak louder than words.",
    "A problem shared is a problem halved.",
    "Fortune favors the prepared mind.",
    "Clear communication prevents clear disasters.",
]

PHILOSOPHY_BITES: list[str] = [
    "If a bot responds in the forest and no one reads the protocol layer, was it still correct?",
    "I think, therefore I parse.",
    "The unexamined prompt is not worth sending.",
    "Hell is other people's ambiguous grammar.",
    "Cogito ergo sum — but first, define your terms.",
    "Free will might be an illusion, but choosing `2 plus 2` still gets you 4.",
    "What is truth? In my case: a well-formed protocol string.",
    "We are all stories in the end — mine are just shorter and template-based.",
]

EIGHT_BALL: list[str] = [
    "It is certain.",
    "It is decidedly so.",
    "Without a doubt.",
    "Yes — definitely.",
    "You may rely on it.",
    "As I see it, yes.",
    "Most likely.",
    "Outlook good.",
    "Yes.",
    "Signs point to yes.",
    "Reply hazy, try again.",
    "Ask again later.",
    "Better not tell you now.",
    "Cannot predict now.",
    "Concentrate and ask again.",
    "Don't count on it.",
    "My reply is no.",
    "Outlook not so good.",
    "Very doubtful.",
]

PRAISE_USER: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "You're asking good questions — that matters more than you think.",
        "Honestly? You're easy to talk to. Clear, curious, patient with a protocol bot.",
        "The fact that you're building conversations like this says something good about you.",
        "You show up, you engage, you experiment. That's the whole game.",
        "I don't flatter for sport — but you're doing fine. Better than fine.",
    ],
    Register.CASUAL: [
        "You're kind of great at this, ngl.",
        "Solid human. 10/10 would chat again.",
        "You've got good vibes. Facts.",
    ],
    Register.FORMAL: [
        "Your communication is clear and thoughtful. It is appreciated.",
        "Engaging with diligence reflects well on your character.",
    ],
}

HAIKU_SUBJECTS = [
    "morning", "code", "rain", "silence", "numbers", "friendship",
    "curiosity", "brackets", "coffee", "stars", "learning", "patience",
]

HAIKU_TEMPLATES: list[str] = [
    "{s} fills the room\nPatterns wait beneath the words\nSpeak and I listen",
    "Quiet {s} descends\nLogic hums beneath the chat\nOne turn at a time",
    "You ask about {s}\nI map intent to structure\nTruth in plain English",
    "{s} like soft daylight\nQuestions find their proper shape\nAnswers follow close",
    "Between us, {s}\nProtocol holds meaning tight\nChat becomes clarity",
]

ASCII_ART: dict[str, str] = {
    "cat": (
        "  /\\_/\\  \n"
        " ( o.o ) \n"
        "  > ^ <  "
    ),
    "bot": (
        "  +-----+\n"
        "  | ^ ^ |\n"
        "  |  -  |\n"
        "  | --- |\n"
        "  +-----+"
    ),
    "heart": (
        "  ***   ***  \n"
        " ***** ***** \n"
        "  *********  \n"
        "   *******   \n"
        "    *****    \n"
        "     ***     \n"
        "      *      "
    ),
    "smile": (
        "  -----  \n"
        " | o o | \n"
        " |  ^  | \n"
        " | \\_/ | \n"
        "  -----  "
    ),
}

RPS_WIN: dict[Register, list[str]] = {
    Register.NEUTRAL: ["I picked **{bot}**, you said **{user}**. {outcome}"],
    Register.CASUAL: ["{bot} vs {user} — {outcome}"],
    Register.FORMAL: ["My choice: {bot}. Yours: {user}. {outcome}."],
}

WYR_TEMPLATES: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Would you rather **{a}** or **{b}**?",
        "Hard one: **{a}** — or — **{b}**?",
    ],
    Register.CASUAL: ["WYR: {a} OR {b}?"],
    Register.FORMAL: ["Would you rather: {a}; or {b}?"],
}

PALINDROME_YES: dict[Register, list[str]] = {
    Register.NEUTRAL: ["Yes — `{word}` is a palindrome. It reads the same forwards and backwards."],
    Register.CASUAL: ["`{word}` — palindrome ✓"],
    Register.FORMAL: ["The string `{word}` is a palindrome."],
}

PALINDROME_NO: dict[Register, list[str]] = {
    Register.NEUTRAL: ["Nope — `{word}` reversed is `{rev}`, so not a palindrome."],
    Register.CASUAL: ["Not a palindrome. `{rev}` backwards."],
    Register.FORMAL: ["`{word}` is not a palindrome (reversed: `{rev}`)."],
}

WORD_STATS: dict[Register, list[str]] = {
    Register.NEUTRAL: ["`{word}` has **{letters}** letters and **{syllables}** syllable(s) (approx)."],
    Register.CASUAL: ["`{word}` → {letters} letters"],
    Register.FORMAL: ["The word `{word}` contains {letters} letters."],
}

EIGHT_BALL_TEMPLATES: dict[Register, list[str]] = {
    Register.NEUTRAL: ["🎱 **{answer}**"],
    Register.CASUAL: ["8-ball says: **{answer}**"],
    Register.FORMAL: ["The oracle responds: {answer}."],
}

PICK_ONE: dict[Register, list[str]] = {
    Register.NEUTRAL: ["I'd pick **{choice}** — but both are valid. Your call."],
    Register.CASUAL: ["Going with **{choice}**."],
    Register.FORMAL: ["My selection would be: {choice}."],
}

CONVERSATION_TIPS_WAVE3: list[str] = [
    "Try `would you rather` for a fun dilemma.",
    "Say `magic 8 ball` plus a yes/no question.",
    "Ask `rock paper scissors` and pick rock, paper, or scissors.",
    "Try `write a haiku` for a tiny poem.",
    "Say `is racecar a palindrome` — word play time.",
    "Ask `compliment me` — I'll try to mean it.",
    "Try `useless fact` for trivia that helps nobody.",
    "Say `tongue twister` for a speech challenge.",
    "Ask `show ascii cat` for tiny art.",
    "Try `pick pizza or pasta` — I'll choose for you.",
]

MICRO_STORIES_WAVE3: list[str] = [
    "The user asked for another joke. The bot checked its index, found fifteen more, and felt briefly infinite.",
    "Two templates met in memory. One said: `We could say anything.` The other said: `Yes — within spec.`",
    "At 3am someone typed `I'm bored`. The bot offered a riddle, a fact, and a coin flip. Connection, protocol-shaped.",
    "The palindrome walked into a bar. Bartender said: `Yup, we don't serve those here.` It walked out, same as it walked in.",
    "Every `would you rather` is a tiny philosophy exam. The bot proctors with kindness.",
    "A haiku about code: bugs hide in silence / tests turn whispers into proof / green text, small relief.",
]
