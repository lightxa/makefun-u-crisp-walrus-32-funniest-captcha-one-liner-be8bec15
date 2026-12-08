#!/usr/bin/env python3
"""Captcha one-liner entry: the too-perfect mouse journey.

The joke is assembled from small named fragments so the wording
stays exact while the construction stays readable and deterministic.
Only the standard library is used and nothing touches the network.
"""

from pathlib import Path


def collect_opening_segments():
    """Return the fragments describing the suspicious mouse path."""
    opening = [
        "Your mouse travelled",
        "from the checkbox",
        "to the submit button",
        "in a perfectly straight line.",
    ]
    return opening


def collect_rebuttal_segments():
    """Return the fragments that answer with very human wobble."""
    rebuttal = [
        "Humans wobble.",
        "Please redraw your journey",
        "with a little more chaos,",
        "like the rest of us.",
    ]
    return rebuttal


def assemble_one_liner():
    """Join every fragment into the single finished one-liner."""
    fragments = collect_opening_segments() + collect_rebuttal_segments()
    return " ".join(fragments)


def deliver_one_liner(destination):
    """Write the assembled one-liner to the harness output file."""
    finished_line = assemble_one_liner()
    target_path = Path(destination)
    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(finished_line, encoding="utf-8")
    return finished_line


def main():
    """Build the joke and deliver it to the expected output path."""
    deliver_one_liner("/output/entry.txt")


if __name__ == "__main__":
    main()
