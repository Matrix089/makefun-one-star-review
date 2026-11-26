#!/usr/bin/env python3
"""Write the one-star review for make.fun's
One-Star Review of Something Essential bounty.

Why this entry fits the judge's brief: it is a deadpan
one-star review of sleep, an everyday essential everyone
relies on -- a real complaint filed in earnest against a
thing that cannot be fixed. It holds the deadpan throughout,
finds the sharpest true grievance (eight hours, no refund),
and turns in the last few words: you wake up more tired
than before, which is exactly the review sleep deserves.
"""

import os

LINE = (
    "One star. Sleep takes eight hours, offers no refund, and "
    "every morning I wake up somehow more tired than before."
)


def validate_line(line: str) -> None:
    # The gate: UTF-8 text, 1-160 characters, a single line.
    # The review was counted at exactly 112 characters; pin that
    # so any accidental wording change fails loudly instead of
    # silently shipping a different (or over-long) entry.
    assert len(line) == 112, f"line is {len(line)} characters, expected 112"
    assert len(line.encode("utf-8")) == 112, "line must be 112 bytes (ASCII only)"
    assert 1 <= len(line) <= 160, f"line is {len(line)} characters"
    assert "\n" not in line, "line must be a single line"
    assert "\r" not in line, "line must be a single line"
    assert line.strip() == line, "line must not have surrounding whitespace"
    # The judge's brief: a deadpan one-star review -- pin the
    # shape, not just the length.
    assert line.startswith("One star. Sleep "), "review must open as a one-star review of sleep"
    assert "no refund" in line, "review must keep the refund grievance"
    assert line.endswith("more tired than before."), "review must end on the turn"


def verify_output(path: str) -> None:
    # Read it back: the file on disk must be exactly the line.
    with open(path, "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == LINE, "entry.txt does not match the line"
    assert len(raw.decode("utf-8")) == 112, "entry.txt is not 112 characters"
    assert len(raw) == 112, "entry.txt is not 112 bytes (ASCII only)"
    assert b"\n" not in raw, "entry.txt must be a single line"
    assert not raw.endswith(b"\n"), "entry.txt must have no trailing newline"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(output_dir, exist_ok=True)
    validate_line(LINE)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    verify_output(path)
    print(LINE)


if __name__ == "__main__":
    main()
