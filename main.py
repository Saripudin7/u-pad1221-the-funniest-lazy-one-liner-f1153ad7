# SPDX-License-Identifier: MIT
"""The Funniest Lazy One-Liner.

Writes a single original one-liner about being lazy to /output/entry.txt.

The gate requires UTF-8 text of 1 to 200 characters, not only whitespace,
so the line is kept short, on one line, and written with no trailing
newline. The output is fully deterministic: the same bytes every run.
"""

import os

# The joke. Original, written for this entry: laziness so complete that
# even doing nothing gets outsourced -- and the hire still slacks off.
JOKE = "I hired an assistant to do nothing for me, but he keeps slacking off."

MAX_CHARS = 200


def build_line() -> str:
    """Return the one-liner, checked against the gate's limits."""
    line = JOKE.strip()
    if not line:
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError("entry exceeds 200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    line = build_line()
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # Read back what was written and confirm it is exactly the line
    # we built, so a silent write failure can never slip through.
    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("written entry does not match the built line")


if __name__ == "__main__":
    main()
