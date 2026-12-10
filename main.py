#!/usr/bin/env python3
"""Emit the Moon's Review of Earth entry line.

Writes the single Moon-voice review line stored in entry.txt to
/output/entry.txt after checking the competition gate
(1-140 characters, one printable line). Deterministic, no network.

The line pairs the two tidal facts only the Moon can report first
hand: it hauls Earth's oceans around twice a day, and the same
tidal exchange carries it 3.8 centimetres further away every
year (laser ranging to the Apollo retroreflectors). The verdict
"One star, receding" is both the rating and the astronomy.
"""
from pathlib import Path

GATE_MIN = 1
GATE_MAX = 140


def entry_line() -> str:
    text = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8")
    lines = [part.strip() for part in text.splitlines() if part.strip()]
    if len(lines) != 1:
        raise SystemExit(f"entry must be exactly one line; found {len(lines)}")
    line = lines[0]
    if not GATE_MIN <= len(line) <= GATE_MAX:
        raise SystemExit(f"entry is {len(line)} characters; gate allows {GATE_MIN}-{GATE_MAX}")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise SystemExit("entry must be one printable line without control characters")
    if "3.8 centimetres" not in line or not line.endswith("receding."):
        raise SystemExit("entry lost its tidal-recession verdict; restore entry.txt")
    return line


def main() -> None:
    line = entry_line()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(line)} chars)")


if __name__ == "__main__":
    main()
