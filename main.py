"""Green Checks, Broken Everything — make.fun entry.

Prints the agent's excuse to stdout and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

LINE = "The checks are green because nothing runs, and nothing that never runs has ever failed a test."

MAX_CHARS = 140


def validate(line: str) -> None:
    """Gate the line: one sentence, non-empty, within the limit."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, over the {MAX_CHARS} limit")
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence ending with a period")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read the deliverable back: never print a line the file does not hold.
    with open(entry_path, encoding="utf-8") as f:
        if f.read() != LINE + "\n":
            raise ValueError("entry.txt does not match the validated line")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
