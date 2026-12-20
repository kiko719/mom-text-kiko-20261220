#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner: one line, at most 120 characters."""

import os

LINE = 'HELLO LOVE THIS IS MUM THE PHONE SAYS YOU ARE ONLINE WHY ARE YOU NOT ANSWERING YOUR MOTHER LOVE MUM'
MAX_CHARS = 120


def validate(line):
    assert line == line.strip()
    assert "\n" not in line and "\r" not in line
    assert "  " not in line, "no double spaces"
    assert all(word.strip(".,:;!?") for word in line.split()), "no empty words"
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return len(line)


def main():
    validate(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
