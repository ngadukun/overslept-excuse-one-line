"""Oversleeping excuse, framed as a workplace resignation.

Design: deny the obvious verb, replace it with an absurd level of
commitment to snoozing, then let the alarm clock quit over it.
That gives one concrete object, one escalation, and a clean punchline
well inside the 120-character ceiling.
"""

from os import environ
from pathlib import Path

LIMIT = 120
WORDS = (
    "I didn't oversleep; I snoozed with such commitment "
    "that my alarm clock filed for early retirement."
)


def validated_line() -> str:
    line = " ".join(WORDS.split())
    if len(line) > LIMIT:
        raise RuntimeError(f"line is {len(line)} chars, limit is {LIMIT}")
    if line.count("\n"):
        raise RuntimeError("entry must be exactly one line")
    return line


def emit() -> Path:
    target_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR") or Path(__file__).parent)
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(validated_line(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
