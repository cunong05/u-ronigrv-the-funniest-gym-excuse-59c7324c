"""The Funniest Gym Excuse — make.fun entry (program/v1).

Writes a single line of text — the funniest excuse for skipping the gym
today — to /output/entry.txt (or $OUTPUT_PATH when set, for local testing).
"""

import os

ENTRY = (
    "I can't go to the gym today \u2014 my motivation filed for remote work "
    "and my trainers are still in the box, unopened, judging me."
)


def validate(text: str) -> None:
    """Gate: mirror the sealed scorer — UTF-8 text, 1-200 chars, one line,
    not only whitespace, and no trailing newline (the newline would count
    as a second, empty line and waste bytes on the Size tie-break)."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} chars, over the 200-char gate")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline characters)")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def main() -> None:
    validate(ENTRY)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Re-read and re-check what was actually written, not just the constant.
    with open(out, encoding="utf-8") as f:
        written = f.read()
    validate(written)
    assert written == ENTRY, "written entry differs from the validated text"


if __name__ == "__main__":
    main()
