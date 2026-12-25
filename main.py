"""Entry for "One Percent, One Last Line": a phone's last words, written to entry.txt."""

import os

LAST_WORDS = (
    "1%... with my dying breath I delivered your text about Linda. "
    "I'm so sorry. It went to Linda."
)


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(LAST_WORDS)
    print(LAST_WORDS)


if __name__ == "__main__":
    main()
