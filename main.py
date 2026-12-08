#!/usr/bin/env python3
"""FlossCoin — a memecoin that holds you to your brushing-and-flossing
routine, and taxes you with a gas fee whenever you fib about it.

This script emits the entry for the One-Line Memecoin Pitch bounty: a
single sentence written to ``entry.txt`` inside the output directory
named by ``MAKEFUN_OUTPUT_DIR`` (``/output`` when unset).

The sentence is a fixed constant, so the program is fully deterministic:
no input, no network access, no randomness, and no model call. The
resulting line is 93 characters long, which sits comfortably inside the
bounty's 1-to-160-character gate.
"""

import os

PITCH = (
    "FlossCoin reminds you to floss twice a day and charges "
    "a gas fee every time you lie about it."
)

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
OUTPUT_MODE = 0o644


def write_entry(output_dir: str) -> str:
    """Write the pitch line to ``entry.txt`` in *output_dir*.

    The bounty gate requires a single line of 1-160 characters, so the
    pitch is validated up front and writing fails loudly if it ever
    stops satisfying that rule.

    Returns the path of the file that was written.
    """
    if not 1 <= len(PITCH) <= 160:
        raise ValueError(
            f"pitch must be 1-160 characters, got {len(PITCH)}"
        )
    if "\n" in PITCH or "\r" in PITCH:
        raise ValueError("pitch must be a single line")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PITCH)
    os.chmod(entry_path, OUTPUT_MODE)
    return entry_path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    write_entry(output_dir)


if __name__ == "__main__":
    main()
