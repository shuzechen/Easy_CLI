#!/usr/bin/env python3
"""
Fake Claude Code — Starter CLI for Building Your Own AI Coding Assistant

This file handles all the front-end (terminal UI) work for you.
Your job: replace the `generate_response()` function with real AI logic!

Usage:
    python3 cli.py

Built-in commands:
    /help   — Show available commands
    /clear  — Clear the screen
    /exit   — Quit the session
"""

import os
import sys

# ─── ANSI color helpers ───────────────────────────────────────────────
# These make the terminal output look nice. No need to modify.
BOLD = "\033[1m"
DIM = "\033[2m"
CYAN = "\033[36m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"
RESET = "\033[0m"


# ─── Banner ───────────────────────────────────────────────────────────

BANNER = f"""
{BOLD}{CYAN}╔══════════════════════════════════════╗
║          Fake Claude Code            ║
╚══════════════════════════════════════╝{RESET}
{DIM}Type /help for available commands.{RESET}
"""


# ══════════════════════════════════════════════════════════════════════
#  ✏️  YOUR WORK GOES HERE
# ══════════════════════════════════════════════════════════════════════

def generate_response(user_input: str) -> str:
    """
    Generate a response to the user's input.

    Currently this just echoes back whatever the user typed.

    ── Your TODO ──────────────────────────────────────────────
    Replace this function body with your own AI logic, e.g.:
      • Call the OpenAI / Anthropic API
      • Maintain a conversation history (list of messages)
      • Add tool-use / function-calling capabilities
      • Implement context from the user's codebase
    ───────────────────────────────────────────────────────────
    """
    # ── Demo: echo the input back ──
    return user_input


# ══════════════════════════════════════════════════════════════════════
#  🔧  CLI INFRASTRUCTURE (no need to modify below)
# ══════════════════════════════════════════════════════════════════════

BUILTIN_COMMANDS = {
    "/help": "Show this help message",
    "/clear": "Clear the terminal screen",
    "/exit": "Exit the session",
}


def handle_builtin(command: str) -> bool:
    """Handle built-in slash commands. Returns True if handled."""
    cmd = command.strip().lower()

    if cmd == "/help":
        print(f"\n{BOLD}Available commands:{RESET}")
        for name, desc in BUILTIN_COMMANDS.items():
            print(f"  {GREEN}{name:<10}{RESET} {desc}")
        print()
        return True

    if cmd == "/clear":
        os.system("cls" if os.name == "nt" else "clear")
        return True

    if cmd == "/exit":
        print(f"\n{DIM}Goodbye!{RESET}")
        sys.exit(0)

    return False


def main():
    """Main REPL loop."""
    print(BANNER)

    while True:
        try:
            user_input = input(f"{GREEN}{BOLD}> {RESET}")
        except (EOFError, KeyboardInterrupt):
            print(f"\n{DIM}Goodbye!{RESET}")
            break

        # Skip empty lines
        if not user_input.strip():
            continue

        # Check for built-in commands first
        if user_input.strip().startswith("/"):
            if handle_builtin(user_input):
                continue
            else:
                print(f"{YELLOW}Unknown command. Type /help for options.{RESET}")
                continue

        # Generate and display the response
        response = generate_response(user_input)
        print(f"\n{CYAN}{response}{RESET}\n")


if __name__ == "__main__":
    main()
