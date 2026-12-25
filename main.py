"""Entry for "One Percent, One Last Line".

The phone spends its last percent on one delivery. Linda is named twice: first as the
subject of the text, then as the person who got it. The second one has to end the line.
"""

import os
import sys
from pathlib import Path

LONGEST = 159  # the brief asks for under 160 characters

LAST_WORDS = (
    "1%... with my dying breath I delivered your text about Linda. "
    "I'm so sorry. It went to Linda."
)


def check(line):
    """Exit with the reason if the line breaks a rule or loses its ending."""
    if not 0 < len(line) <= LONGEST:
        sys.exit(f"{len(line)} characters, allowed are 1 to {LONGEST}")
    if len(line.splitlines()) != 1 or line != line.strip():
        sys.exit("last words are one line, with no space around them")
    if not line.startswith("1%"):
        sys.exit("the battery level has to be clear from the first characters")
    if line.count("Linda") != 2 or not line.endswith("to Linda."):
        sys.exit("Linda belongs in the setup once and at the very end once")


def main():
    check(LAST_WORDS)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LAST_WORDS.encode("utf-8"))
    print(LAST_WORDS)
    print(f"({len(LAST_WORDS)} characters, {LONGEST - len(LAST_WORDS)} to spare, battery at 0%)")


if __name__ == "__main__":
    main()
