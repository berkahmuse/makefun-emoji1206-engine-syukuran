"""Crickets over an empty trading floor, written as one glyph."""
import os
from pathlib import Path

PICK = '🦗'
LIMIT = 280


def validated() -> str:
    value = PICK.strip()
    assert value, "glyph missing"
    assert "\n" not in value, "single line only"
    assert len(value) <= LIMIT, "over the gate limit"
    return value


def publish() -> Path:
    # Silence, checked against the gate before it is written out.
    where = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    where.parent.mkdir(parents=True, exist_ok=True)
    where.write_text(validated() + "\n", encoding="utf-8")
    return where


if __name__ == "__main__":
    publish()
