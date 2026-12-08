"""Funniest CAPTCHA One-Liner entry, variant 2.

Writes a single line, spoken by a CAPTCHA challenge to the human
trying to prove they are not a robot, to /output/entry.txt.
Pure stdlib, deterministic, no network access.

Angle: the machine is suspicious because the human's mouse moved
in a perfectly straight line, which no real human hand ever does.
"""

import os

ENTRY = (
    "Your mouse travelled from the checkbox to the submit button "
    "in a perfectly straight line. Humans wobble. Please redraw "
    "your journey with a little more chaos, like the rest of us."
)


def validate(text):
    """Check the entry against the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 200):
        raise ValueError(
            "entry must be 1 to 200 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
