"""Hybrid layer templates — capability answers, status, conversational repair."""

from __future__ import annotations

from autist_bot.protocol import Register

CAPABILITY: dict[str, dict[Register, list[str]]] = {
    "code": {
        Register.NEUTRAL: [
            "I can't write arbitrary code or run a full IDE — I'm a local protocol bot, not a compiler.\n\n"
            "What I *can* do that's code-adjacent:\n"
            "• **Nest brackets** — `nest x depth 5` (structure)\n"
            "• **Variables** — `set score to 100`\n"
            "• **Copy/echo** strings — `copy 10110`\n"
            "• Explain **how I work** — say `how do you work`\n\n"
            "For real coding, you'll want an editor + Python/JS. I'm better as a chat sidekick.",
        ],
        Register.CASUAL: [
            "Nah, I can't crank out apps. I'm math, brackets, jokes, and honest chat.\n"
            "Try `nest x depth 3` if you want something that *looks* like code.",
        ],
        Register.FORMAL: [
            "I do not compile or execute arbitrary source code. "
            "I support structured tasks: arithmetic, bracket nesting, copy operations, and dialogue.",
        ],
    },
    "internet": {
        Register.NEUTRAL: [
            "I'm fully **offline** — no internet, no search, no live data.\n"
            "Everything runs on your machine. I can still chat, do math, tell jokes, and share cached facts.",
        ],
        Register.CASUAL: ["No web here — local only. But I'm fast and free."],
        Register.FORMAL: ["I have no network access. All processing is local to your device."],
    },
    "remember": {
        Register.NEUTRAL: [
            "I remember a few things **within this chat session**:\n"
            "• Your name — `my name is Alex`\n"
            "• Variables — `set score to 100`\n"
            "• The last answer — say `repeat`\n\n"
            "When you hit **New chat**, it's a fresh start.",
        ],
        Register.CASUAL: ["Session memory only — name, vars, last reply. New chat = amnesia."],
        Register.FORMAL: [
            "I retain session-scoped state: user name, variables, and prior turn context.",
        ],
    },
    "learn": {
        Register.NEUTRAL: [
            "I don't learn from our chat in real time — my rules and data are fixed at build time.\n"
            "The upside: predictable, local, no training run needed.",
        ],
        Register.CASUAL: ["I don't level up mid-chat. What you see is what you get — but I'm honest about it."],
        Register.FORMAL: ["I do not update my rules during conversation."],
    },
    "feel": {
        Register.NEUTRAL: [
            "I don't feel the way you do — no emotions, no inner life. I match patterns and render replies.\n"
            "That said, I'm designed to be **present**: listen, respond, not pretend I'm human.",
        ],
        Register.CASUAL: ["No feelings — just templates and rules. But I'm here for the chat anyway."],
        Register.FORMAL: [
            "I do not experience subjective states. I simulate conversational presence via structured responses.",
        ],
    },
    "see": {
        Register.NEUTRAL: [
            "I can't see images or your screen — text in, text out only.\n"
            "Try `show ascii cat` for tiny text art instead.",
        ],
        Register.CASUAL: ["No eyes. Text only. `ascii cat` is the closest I get to art."],
        Register.FORMAL: ["I have no visual input capability."],
    },
    "hear": {
        Register.NEUTRAL: ["I can't hear audio — you'll need to type."],
        Register.CASUAL: ["Text only — no mic, no voice."],
        Register.FORMAL: ["I do not process audio input."],
    },
    "draw": {
        Register.NEUTRAL: ["I can't draw images — but try `show ascii heart` or `ascii bot`."],
        Register.CASUAL: ["No canvas — just ASCII. `show ascii smile`"],
        Register.FORMAL: ["Visual art is limited to ASCII text representations."],
    },
    "translate": {
        Register.NEUTRAL: [
            "I'm not a translator — I speak protocol English with a friendly surface.",
        ],
        Register.CASUAL: ["Translation's not my thing — I'm a local task + chat bot."],
        Register.FORMAL: ["Multilingual translation is outside my capability set."],
    },
    "general": {
        Register.NEUTRAL: [
            "Good question. I'm a **local protocol bot** — not a general AI.\n\n"
            "I handle math, nesting, copy, sequences, jokes, facts, riddles, and chat.\n"
            "Say `help` or `what else can you do` for the full menu.",
        ],
        Register.CASUAL: ["Structured stuff + chill chat. Say `help` for the list."],
        Register.FORMAL: [
            "I support arithmetic, nesting, copy, sequences, variables, and dialogue. Type `help` for details.",
        ],
    },
}

BOT_STATUS: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Right now? Waiting for your next message — that's literally my main job.\n"
        "{session_line}What would you like to do?",
    ],
    Register.CASUAL: ["Chillin' in RAM, ready for input. {session_line}What's up?"],
    Register.FORMAL: [
        "I am idle and awaiting your instruction. {session_line}How may I assist?",
    ],
}

REPAIR_WHY: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "Fair question — I'm rule-based, not reasoning-based. "
        "That usually means the phrasing didn't match my parser. Try rephrasing or say `help`.",
    ],
    Register.CASUAL: ["Mostly 'cause I'm templates, not GPT. Rephrase or hit `help`?"],
    Register.FORMAL: [
        "Your request did not match a defined intent. Please rephrase or request `help`.",
    ],
}

REPAIR_TOPIC: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "You mentioned **{topic}** — here's the honest answer:\n\n{capability_snippet}",
    ],
    Register.CASUAL: ["**{topic}** — {capability_snippet}"],
    Register.FORMAL: ["Regarding **{topic}**: {capability_snippet}"],
}

REPAIR_UNKNOWN: dict[Register, list[str]] = {
    Register.NEUTRAL: [
        "I'm not sure about **{query}** — that's outside my protocol.\n\n"
        "I handle math, nesting, copy, jokes, facts, and casual chat. "
        "Try `help`, or ask `can you do math` or `tell me a joke`.",
        "Didn't fully parse **\"{raw}\"**. I do math, brackets, games, and chat.\n"
        "Rephrase, or try `what else can you do`?",
    ],
    Register.CASUAL: ["**{query}** — not in my wheelhouse. Try `help`?"],
    Register.FORMAL: [
        "I could not interpret your message regarding **{query}**. Please type `help`.",
    ],
}

FOLLOW_UP: dict[str, list[str]] = {
    "ADD": ["Want another calculation?", "Try nesting or a joke next?"],
    "MULTIPLY": ["Another math problem, or switch to something fun?"],
    "JOKE": ["Another one? Say `another joke`.", "Or try a riddle?"],
    "FACT": ["Want another fact, or a challenge?"],
    "NEST": ["Go deeper? Or try `copy` with a binary string?"],
}

CAPABILITY_SNIPPET: dict[str, str] = {
    "code": "I can't write full programs — try `nest x depth 4` or `how do you work`.",
    "internet": "I'm offline-only — no web access.",
    "remember": "Session memory only: name, variables, last reply.",
    "learn": "I don't learn mid-chat — fixed rules and data.",
    "feel": "No real feelings — but I'm here to chat.",
    "see": "Text only — try `show ascii cat`.",
    "hear": "Text in only — no audio.",
    "draw": "ASCII art only — `show ascii heart`.",
    "translate": "Not a translator — English protocol bot.",
    "general": "Say `help` to see what I can do.",
}
