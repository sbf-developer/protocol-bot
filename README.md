# Autist Bot

Protocol English chatbot — structured intents, friendly surface, runs entirely on your laptop.

## Architecture

```
User text
  → Parser (rules NLU)
  → Executor (compute / logic)
  → Protocol response (internal)
  → Friendly renderer (templates + context)
  → Natural English reply
```

**No GPU. No cloud. No pretraining.** The grammar is pre-coded; variety comes from template pools and session context.

## Quick start

```bash
# Install
pip install -e ".[dev]"
cd frontend && npm install && npm run build && cd ..

# Run (opens browser at http://127.0.0.1:8787)
autist-bot
```

## Dev mode (hot reload UI)

```bash
# Terminal 1
autist-bot --no-open

# Terminal 2
cd frontend && npm run dev
# → http://localhost:5174
```

## Try saying

- `hi how are you?`
- `what is 12 plus 7`
- `add twelve and seven`
- `nest x depth 4`
- `copy 10110`
- `sequence start 3 step 4`
- `set score to 100`
- `help`

Toggle **Protocol** in the UI to see internal representations like `RESPONSE HELLO STATUS=READY`.

## Tests

```bash
pytest
```
