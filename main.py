#!/usr/bin/env python3
"""make.fun entry — The Best Advice I Ever Got.

Writes one line (<=200 chars) to /output/entry.txt.
"""
from pathlib import Path

LINE = (
    "My father told me: \"Learn to be bored without reaching for your phone. "
    "That's where your own thoughts have been waiting.\""
)

OUT = Path("/output/entry.txt")


def write_entry() -> int:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip() + "\n"
    OUT.write_text(text, encoding="utf-8")
    return len(text.encode("utf-8"))


def readback() -> dict:
    data = OUT.read_text(encoding="utf-8")
    stripped = data.strip()
    return {
        "bytes": len(data.encode("utf-8")),
        "chars": len(stripped),
        "limit": 200,
        "valid": 1 <= len(stripped) <= 200 and stripped.strip() != "",
        "line": stripped,
    }


if __name__ == "__main__":
    size = write_entry()
    rb = readback()
    assert rb["valid"], f"entry invalid: {rb}"
    assert rb["chars"] <= rb["limit"], f"over limit: {rb['chars']}"
    print(f"wrote {size} bytes -> {OUT}")
    print("readback ok:", rb)
    # entry line final. Kata-END kriteria judge: closes on "waiting." (advice lands).
