#!/usr/bin/env python3
"""Emit the Moon's Review of Earth entry line.

Writes the single Moon-voice review line to /output/entry.txt after
checking the competition gate (1-140 characters, one printable line).
Deterministic, no network.

The line reports what the Moon watched happen to the six Apollo
flags planted for the cameras: still standing on the surface, but
decades of unfiltered sunlight have bleached every star and stripe
white, so each victory banner now reads as a plain white flag. The
verdict is one word: "Surrender."
"""
from pathlib import Path

ENTRY = "You planted six flags for the cameras; my sunlight bleached every star and stripe white. Surrender."

GATE_MIN = 1
GATE_MAX = 140


def check_gate(text: str) -> None:
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise SystemExit(f"entry is {len(text)} characters; gate allows {GATE_MIN}-{GATE_MAX}")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise SystemExit("entry must be one printable line without control characters")
    if "six flags" not in text or not text.endswith("Surrender."):
        raise SystemExit("entry lost its bleached-flag verdict; restore the line")


def main() -> None:
    check_gate(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
