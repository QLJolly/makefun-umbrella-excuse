#!/usr/bin/env python3
"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "I didn't vanish in the rain\u2014I eloped with the taxi driver you left "
    "me dripping with: he never opens me indoors, forces my runner, or "
    "calls my broken rib 'character.'"
)


def validate(line: str) -> str:
    """Enforce the competition gate before writing anything."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def output_path() -> Path:
    override = os.environ.get("OUTPUT_PATH")
    if override:
        return Path(override)
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        return primary
    except OSError:
        return Path("entry.txt")


def main() -> None:
    text = validate(LINE) + "\n"
    path = output_path()
    try:
        path.write_text(text, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
