#!/usr/bin/env python3
"""Write one line: the funniest excuse for hitting snooze one more time.

The competition gate wants exactly one line of at most 120 characters
written to /output/entry.txt. The excuse itself is the whole entry.

Why this line: the winners of similar one-line excuse contests tend
to be specific, technically true, and a small self-own rather than a
generic joke. So snoozing is framed as discipline, not laziness --
protecting a 214-day streak of not being a morning person, with the
relapse punchline saved for the end.
"""

import os

EXCUSE = (
    "I hit snooze to protect my streak — 214 days of not being a "
    "morning person, and today was not the day to relapse."
)

MAX_CHARS = 120


def validate(line: str) -> str:
    """Hold the line to the gate's rules before anything is written."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    return line


def main() -> None:
    line = validate(EXCUSE)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
