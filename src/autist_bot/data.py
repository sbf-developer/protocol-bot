"""Conversation data — jokes, facts, tips, and social template pools."""

from __future__ import annotations

from autist_bot.protocol import Register

JOKES: list[str] = [
    "Why did the programmer quit? Because they didn't get arrays.",
    "There are 10 types of people: those who understand binary and those who don't.",
    "I told my computer I needed a break. It said: `No problem — I'll go to sleep.`",
    "Why do Java developers wear glasses? Because they don't C#.",
    "A SQL query walks into a bar, walks up to two tables, and asks: `Can I join you?`",
    "Why was the math book sad? It had too many problems.",
    "How many programmers does it take to change a lightbulb? None — it's a hardware problem.",
    "I'd tell you a UDP joke, but you might not get it.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "Parallel lines have so much in common. It's a shame they'll never meet.",
    "I used to hate facial hair, but then it grew on me.",
    "Why don't scientists trust atoms? Because they make up everything.",
    "What do you call a fake noodle? An impasta.",
    "I'm reading a book about anti-gravity. It's impossible to put down.",
    "Why did the scarecrow win an award? He was outstanding in his field.",
]

FUN_FACTS: list[str] = [
    "Honey never spoils. Archaeologists have found 3,000-year-old honey that's still edible.",
    "Octopuses have three hearts and blue blood.",
    "A day on Venus is longer than a year on Venus.",
    "Bananas are berries, but strawberries aren't.",
    "The shortest war in history lasted 38 minutes (Britain vs Zanzibar, 1896).",
    "Sharks existed before trees — by about 50 million years.",
    "Your brain uses about 20% of your body's energy despite being ~2% of your mass.",
    "There's a species of jellyfish that can revert to its juvenile form — biological immortality.",
    "The word 'set' has the most definitions in the English language (430+ in Oxford).",
    "Hot water freezes faster than cold water under certain conditions (Mpemba effect).",
    "A group of flamingos is called a flamboyance.",
    "The Eiffel Tower grows about 6 inches taller in summer due to thermal expansion.",
    "Cleopatra lived closer in time to the Moon landing than to the building of the Great Pyramid.",
    "Wombat poop is cube-shaped.",
    "There are more possible chess games than atoms in the observable universe.",
]

CONVERSATION_TIPS: list[str] = [
    "Try asking me `what is 15 times 8` for a quick math hit.",
    "Say `nest hello depth 5` if you want to see bracket nesting in action.",
    "You can store numbers with `set score to 100` and retrieve them later.",
    "Ask `tell me a joke` if you want a break from tasks.",
    "Try `sequence start 2 step 3 length 7` for a number pattern.",
    "Say `what time is it` — I know the local time on your machine.",
    "Try `copy 110101` — binary strings are fun to echo.",
    "Ask `how do you work` if you're curious about my architecture.",
    "Mix casual chat with tasks — I handle both in the same conversation.",
    "Say `list my variables` after storing a few values.",
]

from autist_bot.data_catalog import (  # noqa: E402
    CONVERSATION_TIPS_EXTRA,
    FUN_FACTS_EXTRA,
    JOKES_EXTRA,
)
from autist_bot.data_catalog_v2 import (  # noqa: E402
    CONVERSATION_TIPS_WAVE3,
    FUN_FACTS_WAVE3,
    JOKES_WAVE3,
)

JOKES.extend(JOKES_EXTRA)
JOKES.extend(JOKES_WAVE3)
FUN_FACTS.extend(FUN_FACTS_EXTRA)
FUN_FACTS.extend(FUN_FACTS_WAVE3)
CONVERSATION_TIPS.extend(CONVERSATION_TIPS_EXTRA)
CONVERSATION_TIPS.extend(CONVERSATION_TIPS_WAVE3)

MOOD_RESPONSES: dict[str, dict[Register, list[str]]] = {
    "bored": {
        Register.NEUTRAL: [
            "Bored? Try a quick challenge: `what is 17 times 13` or ask for a joke.",
            "Fair enough. Want a fun fact, a math puzzle, or bracket nesting?",
        ],
        Register.CASUAL: ["Same vibe sometimes. Hit me with `tell me a joke` or some wild nesting."],
        Register.FORMAL: [
            "If you wish to pass the time productively, I can offer arithmetic, sequences, or trivia.",
        ],
    },
    "tired": {
        Register.NEUTRAL: [
            "Rest is valid. I'm here when you need something light — math, a joke, or just chat.",
            "Take it easy. No pressure — say `help` whenever you're ready.",
        ],
        Register.CASUAL: ["Feel that. Low-effort mode: just say `joke` or `2 plus 2`."],
        Register.FORMAL: ["Understood. I shall remain available at your convenience."],
    },
    "sad": {
        Register.NEUTRAL: [
            "I'm a bot, so I won't pretend to fully get it — but I'm here if you want company or a distraction.",
            "Sorry you're having a rough time. Want something easy? A joke, a fact, or simple math?",
        ],
        Register.CASUAL: ["Hey — I'm around. Joke? Fact? Whatever helps a little."],
        Register.FORMAL: [
            "I acknowledge your state. Please let me know if I can assist with anything at all.",
        ],
    },
    "happy": {
        Register.NEUTRAL: [
            "Good to hear! Want to channel that energy into a math challenge or something fun?",
            "Love that. What's next — a task, a joke, or more chat?",
        ],
        Register.CASUAL: ["Nice! Let's do something fun — math, nesting, or a joke?"],
        Register.FORMAL: ["Excellent. How may I assist you today?"],
    },
    "stressed": {
        Register.NEUTRAL: [
            "Stress is rough. I can keep things simple — one small task at a time, no rush.",
            "Let's keep it easy. Try one thing: a quick calculation or `tell me a fun fact`.",
        ],
        Register.CASUAL: ["Rough day? One thing at a time. I got you."],
        Register.FORMAL: [
            "I understand. Please proceed at your own pace; I am ready when you are.",
        ],
    },
}

ANYTHING_ELSE: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Plenty more! I can do **math**, **bracket nesting**, **copy/echo**, **sequences**, "
        "**variables**, **jokes**, **fun facts**, and casual chat.\n\n"
        "Try: `divide 20 by 4`, `tell me a joke`, or `how do you work`",
        "Yes — here's a sampler:\n"
        "• `what is 100 divided by 5`\n"
        "• `nest x depth 6`\n"
        "• `tell me something interesting`\n"
        "• `set level to 42`\n"
        "• `what time is it`\n\n"
        "Or just keep chatting — I don't mind.",
    ],
    Register.CASUAL: [
        "Oh yeah — math, brackets, copy, jokes, facts, variables, time checks...\nThrow something at me.",
    ],
    Register.FORMAL: [
        "Certainly. Beyond basic arithmetic, I support division, nesting, sequences, "
        "variable storage, jokes, trivia, and time queries. Please specify your request.",
    ],
}

HOW_WORKS: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Here's my stack:\n\n"
        "1. **You talk** — casual English, no special syntax required\n"
        "2. **Parser** — maps your words to a typed intent (like `ADD` or `GREET`)\n"
        "3. **Executor** — runs the logic (math, nesting, etc.)\n"
        "4. **Protocol** — internal truth layer (`RESULT EXPR A=12 B=7...`)\n"
        "5. **Renderer** — turns that into friendly English\n\n"
        "Toggle **Protocol** in the header to peek under the hood. No cloud, no GPU — all local rules.",
    ],
    Register.FORMAL: [
        "I operate via a five-layer pipeline: natural language parsing, intent execution, "
        "protocol representation, template-based rendering, and session state. "
        "All processing occurs locally without external API calls.",
    ],
    Register.CASUAL: [
        "You talk → I parse → I compute → protocol string → nice reply.\n"
        "Flip the Protocol toggle to see the nerdy middle layer. All on your machine.",
    ],
}

COMPLIMENT: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Thanks! I try to be clear and useful. What should we do next?",
        "Appreciate that. Ready for another task or more chat?",
        "Kind of you. I'm literally template pools and rules — but I'll take it.",
    ],
    Register.CASUAL: ["Ha, thanks! You're not so bad yourself. What's next?"],
    Register.FORMAL: ["Thank you. I am pleased to be of service. How may I assist further?"],
}

CONFUSED: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "No worries — I can clarify. Was it about my last answer, or something you want to try?\n\n"
        "Say `help` for a full list, or `repeat` to see my last reply again.",
        "Let me simplify: I understand **math**, **nesting**, **copy**, **chat**, and **jokes**.\n"
        "Try one exact phrase like `what is 8 plus 5` and we'll go from there.",
    ],
    Register.CASUAL: ["All good — want me to repeat that, or try `help` for examples?"],
    Register.FORMAL: [
        "I apologize for the confusion. Please type `help` for available commands, "
        "or `repeat` to hear my previous response again.",
    ],
}

APOLOGY: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "No need to apologize — we're good. What would you like to do?",
        "It's fine, really. How can I help?",
    ],
    Register.CASUAL: ["You're fine! What's up?"],
    Register.FORMAL: ["No apology necessary. Please proceed with your request."],
}

INSULT: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "I'm a protocol bot — insults aren't in my grammar, but I'm still here if you need something.",
        "Fair criticism of a template-based bot. Want to try a task instead?",
    ],
    Register.CASUAL: ["Ouch. Anyway — math? joke? something?"],
    Register.FORMAL: [
        "I acknowledge your feedback. I remain available should you require assistance.",
    ],
}

TIME_TEMPLATES: dict[Register, list[str]] = {
    Register.NEUTRAL: ["It's **{time}** on **{date}** (your local machine time)."],
    Register.FORMAL: ["The current local time is {time} on {date}."],
    Register.CASUAL: ["Clock says **{time}** — {date}."],
}

NAME_SET: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Got it — I'll remember you as **{name}**. Nice to meet you, {name}!",
        "Noted: your name is {name}. Hello, {name}!",
    ],
    Register.CASUAL: ["{name}! Solid name. I'll remember that."],
    Register.FORMAL: ["Understood. I shall address you as {name}. Pleased to make your acquaintance."],
}

NAME_GET: dict[Register, list[str]] = {
    Register.NEUTRAL: ["Your name is **{name}** — you told me earlier."],
    Register.FORMAL: ["You introduced yourself as {name}."],
    Register.CASUAL: ["You're {name}!"],
}

NAME_UNKNOWN: dict[Register, list[str]] = {
    Register.NEUTRAL: ["I don't know your name yet. Tell me: `my name is Alex`"],
    Register.FORMAL: ["You have not provided your name. You may say: my name is [your name]."],
    Register.CASUAL: ["No clue yet — say `my name is ...`"],
}

LIST_VARS_EMPTY: dict[Register, list[str]] = {
    Register.NEUTRAL: ["No variables stored yet. Try: `set score to 100`"],
    Register.CASUAL: ["Nothing saved yet — `set x to 42` to start."],
    Register.FORMAL: ["No variables are currently stored in this session."],
}

LIST_VARS: dict[Register, list[str]] = {
    Register.NEUTRAL: ["Stored variables:\n{var_list}"],
    Register.FORMAL: ["Current session variables:\n{var_list}"],
    Register.CASUAL: ["Your vars:\n{var_list}"],
}

DIVIDE_BY_ZERO: dict[Register, list[str]] = {
    Register.NEUTRAL: ["Can't divide {a} by zero — that's undefined in arithmetic."],
    Register.FORMAL: ["Division by zero is undefined. Please provide a non-zero divisor."],
    Register.CASUAL: ["Can't divide by zero — math says no."],
}

THANKS_AFTER_TASK: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "You're welcome! Need another calculation or something different?",
        "Happy to help. Want to try nesting or a joke next?",
    ],
    Register.CASUAL: ["Anytime! What's next?"],
    Register.FORMAL: ["You are welcome. Please let me know if further assistance is required."],
}

THANKS_GENERAL: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "You're welcome! Happy to help.",
        "Anytime! Let me know if you need anything else.",
        "Glad I could help!",
        "No problem — what else can I do?",
    ],
    Register.CASUAL: ["Sure thing!", "Np!", "You got it."],
    Register.FORMAL: ["You are most welcome.", "It is my pleasure to assist."],
}

UNKNOWN_HINTS: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "I'm not sure I got that. I handle **math**, **nesting**, **copy**, **jokes**, **facts**, "
        "and casual chat. Try `help` or `what else can you do`.",
        "Hmm, outside my protocol. Examples: `what is 6 times 7`, `tell me a joke`, `nest x depth 3`.",
        "Didn't parse that one. Want to try `help`, a math question, or `tell me something interesting`?",
    ],
    Register.FORMAL: [
        "I was unable to interpret your message. Please try `help` or rephrase your request.",
    ],
    Register.CASUAL: ["Missed that one — try `help` or hit me with math/a joke?"],
}

HELP_EXTENDED: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Here's the full menu:\n\n"
        "**Tasks**\n"
        "• Math — `what is 12 plus 7`, `20 divided by 4`, `help me figure out 2 times 8`\n"
        "• Nest — `nest x depth 3`, `wrap hello in 4 brackets`\n"
        "• Copy — `copy 10110`, `echo hello`\n"
        "• Sequence — `sequence start 3 step 4 length 6`\n"
        "• Variables — `set score to 100`, `list my variables`\n\n"
        "**Chat**\n"
        "• Greetings, thanks, jokes, facts, quotes, riddles, micro-stories\n"
        "• `how do you work`, `what time is it`, `my name is Sam`\n"
        "• `flip a coin`, `roll a dice`, `random number 1 to 100`\n"
        "• `give me a challenge`, `encourage me`, `compare 42 and 17`\n"
        "• `would you rather`, `magic 8 ball`, `rock paper scissors`\n"
        "• `write a haiku`, `useless fact`, `compliment me`\n"
        "• `pick pizza or pasta`, `is racecar a palindrome`\n"
        "• `what else can you do`, `I'm bored`, `another one`\n\n"
        "Talk naturally — I'll map it to protocol under the hood.",
    ],
    Register.FORMAL: [
        "I support: arithmetic (including division), bracket nesting, copy/echo, "
        "sequences, variables, jokes, trivia, time queries, and structured dialogue.",
    ],
    Register.CASUAL: [
        "The hits:\n"
        "• math (`12 plus 7`, `100 divided by 5`)\n"
        "• brackets, copy, sequences, vars\n"
        "• jokes, facts, time, `how do you work`\n"
        "• chill chat — hi, thanks, bye, I'm bored\n"
        "Just type.",
    ],
}

GREET_WITH_NAME: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Hey {name}! Good to see you again. What are we doing today?",
        "Hi {name}! Ready when you are.",
    ],
    Register.CASUAL: ["Yo {name}! What's good?"],
    Register.FORMAL: ["Hello {name}. How may I assist you today?"],
}
