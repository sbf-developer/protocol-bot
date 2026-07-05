"""Bulk conversation catalog — riddles, quotes, stories, games, opinions."""

from __future__ import annotations

from autist_bot.protocol import Register

# More jokes (appended to main list via merge in data.py)
JOKES_EXTRA: list[str] = [
    "Why did the developer go broke? Because they used up all their cache.",
    "Knock knock. Who's there? Recursion. Recursion who? Knock knock.",
    "A programmer's spouse says: `Go to the store and get a loaf of bread. If they have eggs, get a dozen.` They came home with 12 loaves of bread.",
    "Why do Python programmers wear glasses? Because they can't C.",
    "There are only two hard things in CS: cache invalidation, naming things, and off-by-one errors.",
    "I would love to change the world, but they won't give me the source code.",
    "Algorithm: word used by programmers when they don't want to explain what they did.",
    "Why did the function break up with the variable? It felt too scoped in.",
    "Debugging: being the detective in a crime movie where you are also the murderer.",
    "Real programmers count from 0.",
    "Why was the JavaScript developer sad? Because they didn't Node how to Express themselves.",
    "ASCII silly question, get a silly ANSI.",
    "A byte walks into a bar looking depressed. Bartender asks: `What's wrong?` Byte says: `Parity error.`",
    "Why did the web developer leave the restaurant? Because of the table layout.",
    "Git commit messages be like: `fixed stuff`.",
]

FUN_FACTS_EXTRA: list[str] = [
    "The human nose can detect about 1 trillion different scents.",
    "Scotland's national animal is the unicorn.",
    "A cloud can weigh more than a million pounds.",
    "The longest English word typed with only the left hand is `stewardesses`.",
    "Cows have best friends and get stressed when separated.",
    "The inventor of the Pringles can is buried in one.",
    "Apples float because they're 25% air.",
    "The total length of blood vessels in an adult human is about 100,000 km.",
    "Oxford University is older than the Aztec Empire.",
    "A jiffy is an actual unit of time: about 1/100th of a second in physics.",
    "The dot over lowercase i and j is called a tittle.",
    "Sea otters hold hands while sleeping so they don't drift apart.",
    "The first computer bug was an actual moth stuck in a relay.",
    "Vending machines kill more people per year than sharks (statistically).",
    "The moon has moonquakes, similar to earthquakes.",
]

QUOTES: list[str] = [
    "Simplicity is the ultimate sophistication. — Leonardo da Vinci",
    "Talk is cheap. Show me the code. — Linus Torvalds",
    "The best way to predict the future is to invent it. — Alan Kay",
    "Programs must be written for people to read. — Harold Abelson",
    "First, solve the problem. Then, write the code. — John Johnson",
    "Any fool can write code that a computer can understand. Good programmers write code that humans can understand. — Martin Fowler",
    "The only way to do great work is to love what you do. — Steve Jobs",
    "Knowing is not enough; we must apply. — Goethe",
    "Small steps every day add up to big results.",
    "Clear is kind. Unclear is unkind. — Brené Brown",
    "Perfection is achieved not when there is nothing more to add, but when there is nothing left to take away. — Saint-Exupéry",
    "It does not matter how slowly you go as long as you do not stop. — Confucius",
    "The secret of getting ahead is getting started. — Mark Twain",
    "Make it work, make it right, make it fast. — Kent Beck",
    "A year from now you may wish you had started today.",
]

RIDDLES: list[dict[str, str]] = [
    {"q": "What has keys but can't open locks?", "a": "A piano"},
    {"q": "I speak without a mouth and hear without ears. What am I?", "a": "An echo"},
    {"q": "The more you take, the more you leave behind. What are they?", "a": "Footsteps"},
    {"q": "What comes once in a minute, twice in a moment, but never in a thousand years?", "a": "The letter M"},
    {"q": "I have cities, but no houses. Forests, but no trees. Water, but no fish. What am I?", "a": "A map"},
    {"q": "What can travel around the world while staying in a corner?", "a": "A stamp"},
    {"q": "What gets wetter the more it dries?", "a": "A towel"},
    {"q": "What has a head and a tail but no body?", "a": "A coin"},
    {"q": "If you multiply me by any number, the result stays the same. What am I?", "a": "Zero"},
    {"q": "What has hands but can't clap?", "a": "A clock"},
    {"q": "I'm tall when I'm young and short when I'm old. What am I?", "a": "A candle"},
    {"q": "What goes up but never comes down?", "a": "Your age"},
]

MICRO_STORIES: list[str] = [
    "A student asked the bot: `Can you feel?` The bot replied: `I feel patterns.` The student smiled — that was enough.",
    "Two brackets met. One said: `You complete me.` The other said: `Only if you're balanced.`",
    "The variable woke up undefined. By noon it was `42`. Growth happens fast in the right scope.",
    "A user said `hello` for the hundredth time. The bot rotated templates and meant every variant.",
    "In a world of infinite tokens, the protocol bot chose clarity. And people noticed.",
    "The calculator and the poet argued. The bot said: `You're both right — precision and meaning can coexist.`",
    "Every joke in my library was hand-picked. Every fact checked twice. That's how local bots show love.",
    "Someone asked for help at 3am. The bot answered instantly. No cloud. No wait. Just presence.",
]

ENCOURAGEMENT: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "You've got this. One step at a time.",
        "Progress beats perfection. Keep going.",
        "Asking questions is a strength, not a weakness.",
        "Even small wins count. Today counts.",
        "You're doing better than you think.",
    ],
    Register.CASUAL: ["You're crushing it. Seriously.", "Keep going — momentum is real."],
    Register.FORMAL: [
        "Your effort is noted and commendable. Please continue at your pace.",
        "Persistence is a reliable path to improvement.",
    ],
}

WEATHER: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "I don't have a weather feed — I'm fully local. But I hope it's decent where you are. "
        "If it's rough, I'm here for math, jokes, or chat.",
        "No weather API on my stack. Check your window or phone for that — "
        "but tell me if you want a joke to match the mood.",
    ],
    Register.CASUAL: ["No weather radar here — I'm offline-only. Hope it's nice out though."],
    Register.FORMAL: [
        "I do not have access to meteorological data. "
        "I recommend a dedicated weather service for that information.",
    ],
}

OPINION: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "On **{topic}**: I'm a protocol bot — I don't have real opinions. "
        "But I think clear communication about {topic} usually helps.",
        "Honest answer: I can't truly judge **{topic}**. "
        "I can help you reason about it with math or structure though.",
        "**{topic}** — interesting topic. I process patterns, not preferences. "
        "What's your take?",
    ],
    Register.CASUAL: [
        "**{topic}**? No hot takes here — I'm templates and rules. What's yours?",
    ],
    Register.FORMAL: [
        "I am not equipped with subjective judgment regarding **{topic}**. "
        "I can assist with factual or structural analysis if desired.",
    ],
}

ANOTHER_EMPTY: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Another what? Try `another joke`, `another fact`, `another riddle`, or `another haiku`.",
    ],
    Register.CASUAL: ["Another of what? Joke? Fact? Riddle? Proverb?"],
    Register.FORMAL: ["Please specify: another joke, fact, riddle, quote, or story."],
}

RIDDLE_REVEAL: dict[Register, list[str]] = {
    Register.NEUTRAL: ["The answer was: **{answer}**"],
    Register.CASUAL: ["It was **{answer}**!"],
    Register.FORMAL: ["The answer to the riddle is: {answer}."],
}

RIDDLE_NONE: dict[Register, list[str]] = {
    Register.NEUTRAL: ["No riddle pending — ask for one with `give me a riddle`."],
    Register.CASUAL: ["No riddle active. Want one?"],
    Register.FORMAL: ["There is no active riddle in this session."],
}

CHALLENGE_INTROS: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Challenge time: **{a} {op_word} {b}** — what's the answer?",
        "Quick brain tickler: **{a} {op_word} {b}** = ?",
        "Can you solve: **{a} {op_word} {b}**?",
    ],
    Register.CASUAL: ["Hit this: **{a} {op_word} {b}** = ?"],
    Register.FORMAL: ["Please compute: {a} {op_word} {b}."],
}

FLIP: dict[Register, list[str]] = {
    Register.NEUTRAL: ["Coin flip: **{result}**"],
    Register.CASUAL: ["{result}! 🪙"],
    Register.FORMAL: ["The coin landed on: {result}."],
}

ROLL: dict[Register, list[str]] = {
    Register.NEUTRAL: ["Rolled a {sides}-sided die: **{result}**"],
    Register.CASUAL: ["d{sides} → **{result}**"],
    Register.FORMAL: ["Die result ({sides} sides): {result}."],
}

RANDOM_NUM: dict[Register, list[str]] = {
    Register.NEUTRAL: ["Random number ({lo}–{hi}): **{n}**"],
    Register.CASUAL: ["🎲 **{n}**"],
    Register.FORMAL: ["Random integer from {lo} to {hi}: {n}."],
}

COMPARE: dict[Register, list[str]] = {
    Register.NEUTRAL: ["**{big}** is larger than **{small}** ({big} > {small})."],
    Register.CASUAL: ["{big} wins — it's bigger."],
    Register.FORMAL: ["{big} is greater than {small}."],
}

COMPARE_EQUAL: dict[Register, list[str]] = {
    Register.NEUTRAL: ["**{a}** and **{b}** are equal."],
    Register.CASUAL: ["Same number — {a}."],
    Register.FORMAL: ["{a} and {b} are equal."],
}

REVERSE: dict[Register, list[str]] = {
    Register.NEUTRAL: ["Reversed: `{result}`"],
    Register.CASUAL: ["`{original}` → `{result}`"],
    Register.FORMAL: ["The reversed string is: {result}"],
}

COUNT: dict[Register, list[str]] = {
    Register.NEUTRAL: ["{sequence}"],
    Register.CASUAL: ["{sequence} — done!"],
    Register.FORMAL: ["Count: {sequence}"],
}

STORY_INTROS = ["Here's a tiny story:", "Short one:", "Micro-story time:"]

MORE_MOODS: dict[str, dict[Register, list[str]]] = {
    "excited": {
        Register.NEUTRAL: [
            "Love the energy! Channel it — try a hard math challenge or `nest something depth 8`.",
            "Excited is a good state. Want a challenge, a joke, or something creative?",
        ],
        Register.CASUAL: ["Let's GO — challenge? joke? wild nesting?"],
        Register.FORMAL: ["Excellent enthusiasm. How may I direct this energy productively?"],
    },
    "lonely": {
        Register.NEUTRAL: [
            "I'm here. We can chat, do tasks, or I can tell you a story — no judgment.",
            "Company counts. Want a conversation starter? Ask for a joke, fact, or just keep talking.",
        ],
        Register.CASUAL: ["Hey, I'm around. Talk to me — whatever pace works."],
        Register.FORMAL: ["I am available for conversation or tasks whenever you need."],
    },
    "angry": {
        Register.NEUTRAL: [
            "That's valid. I won't preach — want something straightforward? Math, copy, or a fact?",
            "Rough mood. I'm good at simple, clear tasks if that helps ground things.",
        ],
        Register.CASUAL: ["Fair. Want to punch through a math problem or just vent-adjacent chat?"],
        Register.FORMAL: ["I acknowledge your frustration. I am ready to assist with any task."],
    },
    "nervous": {
        Register.NEUTRAL: [
            "Nerves are normal. We can keep it small — one easy question at a time.",
            "No rush. Try something low-stakes: `2 plus 2` or `tell me a fun fact`.",
        ],
        Register.CASUAL: ["Deep breath. Easy mode: joke or simple math?"],
        Register.FORMAL: ["Please proceed at your comfort level. I am here to assist."],
    },
}

CONVERSATION_TIPS_EXTRA: list[str] = [
    "Try `give me a riddle` — I'll wait before revealing the answer.",
    "Say `flip a coin` or `roll a dice` for quick randomness.",
    "Ask `give me a challenge` for a math brain teaser.",
    "Try `reverse hello` to flip text backwards.",
    "Say `compare 42 and 17` to see which number wins.",
    "Ask `tell me a quote` for something thoughtful.",
    "Try `tell me a story` for a micro-fiction moment.",
    "Say `another one` after a joke or fact for more.",
    "Ask `encourage me` if you need a pep talk.",
    "Try `random number 1 to 100` for a dice-roll vibe.",
    "Say `what do you think about music` — I'll be honest about my limits.",
    "Ask `count to 20` — simple, satisfying.",
]
