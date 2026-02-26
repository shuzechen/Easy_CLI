# Fake Claude Code — Starter Template

A ready-to-use CLI shell for building your own AI coding assistant.
All the terminal UI is handled for you — **your job is to make it smart**.

## Quick Start

```bash
python3 cli.py
```

## What You Get

| Feature | Details |
|---------|---------|
| Colored prompt & output | ANSI styling, works on macOS / Linux / WSL |
| Built-in commands | `/help`, `/clear`, `/exit` |
| Extension point | `generate_response()` — one function to replace |

## Your Task

Open `cli.py` and find the `generate_response()` function (clearly marked with ✏️).
Right now it just echoes the input. Replace it with your own logic:

```python
def generate_response(user_input: str) -> str:
    # TODO: call an LLM API, maintain conversation history, etc.
    return user_input  # ← replace this
```

Good luck! 🚀
