#!/usr/bin/env python3
"""Write a one-line out-of-office auto-reply to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Until Thursday I'm Juror No. 7, legally barred from judging anything, "
    "including your email, which was honestly my favorite part of the job."
)


def validate(entry: str) -> None:
    # Gate: UTF-8 text of 1-200 characters, not only white space.
    # Keep a margin under the cap and reject padding that could
    # turn the single auto-reply line into a multi-line message.
    assert 1 <= len(entry) <= 200, "entry must be 1-200 characters"
    assert len(entry.encode("utf-8")) <= 200, "entry must be at most 200 bytes"
    assert entry == entry.strip(), "entry must not have leading/trailing space"
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert "  " not in entry, "entry must use single spaces"


def main() -> None:
    validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
