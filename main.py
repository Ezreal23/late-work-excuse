#!/usr/bin/env python3
"""Write the one-line entry: the funniest excuse for being late to work."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — my cat sat on my laptop, sent you my resignation "
    "draft, and I had to rush in to un-quit in person."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    raw = entry_path.read_bytes()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    assert text.endswith("\n") and not text.endswith("\n\n"), (
        "must end with exactly one newline"
    )
    line = text[:-1]
    assert "\n" not in line and "\r" not in line, "must be a single line"
    assert line.strip(), "must not be only whitespace"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 characters, got {len(text)}"
    assert line == LINE
    print(f"OK {len(line)} chars (+newline={len(text)}): {line}")


if __name__ == "__main__":
    main()
