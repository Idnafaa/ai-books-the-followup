#!/usr/bin/env python3
"""One-line forecast for 2030.

The joke is built from three escalating beats: the assistant attends,
the assistant summarises, and then bureaucracy quietly wins by booking
a meeting about the summary nobody opened. Automation arrives; the
calendar survives it.
"""

import os
from pathlib import Path

# Each beat earns the next one, so they are stored in reading order and
# joined with single spaces rather than kept as one opaque string.
BEATS = [
    "In 2030, my AI will attend the meeting,",
    "write the summary,",
    "and book a follow-up meeting to discuss why nobody read it.",
]

MAX_CHARS = 160  # bounty gate: entry.txt holds 1-160 characters


def prediction() -> str:
    """Assemble the forecast from its beats."""
    return " ".join(BEATS)


def assert_within_gate(text: str) -> None:
    """Refuse to write anything the sealed scorer would reject."""
    if text.strip() != text or "\n" in text:
        raise SystemExit("prediction must be a single trimmed line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"prediction is {len(text)} chars; gate is 1-{MAX_CHARS}")


def output_directory() -> Path:
    """Prefer the harness variable, fall back to the plain one, then /output."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = os.getenv(name, "").strip()
        if chosen:
            return Path(chosen)
    return Path("/output")


def main() -> None:
    text = prediction()
    assert_within_gate(text)
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {destination} ({len(text)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
