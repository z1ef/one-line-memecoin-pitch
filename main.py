#!/usr/bin/env python3
"""One-Line Memecoin Pitch — FlossCoin, the memecoin that keeps you honest
about flossing, and bills you when you are not.

Writes one fixed sentence to /output/entry.txt. Fully deterministic: the
text is a constant — no input, no network, no randomness, no model call.
The output is a single line, 93 characters, well inside the 1-160 gate.
"""

import os

LINE = "FlossCoin reminds you to floss twice a day and charges a gas fee every time you lie about it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
