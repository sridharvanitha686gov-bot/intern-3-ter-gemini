"""Small interactive terminal chat client for the Gemini API."""

from __future__ import annotations

import os
import sys
from typing import Any


DEFAULT_MODEL = "gemini-2.5-flash"


def load_dotenv(path: str | None = None) -> None:
    """Load simple KEY=VALUE entries from a local .env file."""

    if path is None:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")

    if not os.path.isfile(path):
        return

    try:
        with open(path, "r", encoding="utf-8") as env_file:
            for raw_line in env_file:
                line = raw_line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip().strip("'").strip('"')
                if key and key not in os.environ:
                    os.environ[key] = value
    except OSError as exc:
        print(f"Warning: could not read {path}: {exc}")


def get_field(value: Any, name: str, default: Any = None) -> Any:
    """Read a field from either an SDK object or a dictionary."""

    if isinstance(value, dict):
        return value.get(name, default)
    return getattr(value, name, default)


def print_help() -> None:
    print(
        "\nCommands:\n"
        "  /help   Show this help message\n"
        "  /reset  Start a new conversation\n"
        "  /quit   Exit the chat\n"
    )


def stream_reply(chat: Any, prompt: str) -> bool:
    """Send one prompt and print the streamed model response."""

    response_text = False
    for chunk in chat.send_message_stream(prompt):
        text = get_field(chunk, "text", "")
        if text:
            response_text = True
            print(text, end="", flush=True)
    print()
    if not response_text:
        print("(Gemini returned no text.)")
    return response_text


def main() -> int:
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print(
            "Missing GEMINI_API_KEY. Create a key at https://aistudio.google.com/api-keys "
            "and set it before starting the chat."
        )
        if os.name == "nt":
            print('PowerShell:  $env:GEMINI_API_KEY = "your-api-key"')
        else:
            print('macOS/Linux: export GEMINI_API_KEY="your-api-key"')
        return 1

    try:
        from google import genai
    except ImportError:
        print("The Gemini SDK is not installed. Run: python -m pip install -r requirements.txt")
        return 1

    model = os.getenv("GEMINI_MODEL", DEFAULT_MODEL)
    client = genai.Client(api_key=api_key)
    chat = client.chats.create(model=model)

    print("+----------------------------------------+")
    print("|          Gemini Terminal Chat          |")
    print("+----------------------------------------+")
    print(f"Model: {model}")
    print("Type /help for commands. Press Ctrl+C or type /quit to exit.\n")

    while True:
        try:
            prompt = input("you > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return 0

        if not prompt:
            continue
        if prompt.lower() in {"/quit", "/exit"}:
            print("Goodbye!")
            return 0
        if prompt.lower() == "/help":
            print_help()
            continue
        if prompt.lower() == "/reset":
            chat = client.chats.create(model=model)
            print("Conversation reset.\n")
            continue

        print("gemini > ", end="", flush=True)
        try:
            stream_reply(chat, prompt)
        except Exception as exc:  # SDK errors vary by transport and API version.
            print(f"\nError: {exc}")
            print("Your conversation is still available; you can try the message again.\n")


if __name__ == "__main__":
    sys.exit(main())
