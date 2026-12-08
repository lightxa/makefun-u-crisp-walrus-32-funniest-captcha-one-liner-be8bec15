"""Funniest CAPTCHA One-Liner entry.

Writes a single line, spoken by a CAPTCHA challenge to the human
trying to prove they are not a robot, to /output/entry.txt.
Pure stdlib, deterministic, no network access.
"""

ENTRY = (
    "You clicked all nine traffic lights in under a second. "
    "Suspiciously perfect. Real humans hesitate, misclick, and sigh, "
    "so please try again, slower, and be a little worse at this, "
    "like everyone else."
)


def validate(text):
    """Check the entry against the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1 to 200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main():
    entry = validate(ENTRY)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
