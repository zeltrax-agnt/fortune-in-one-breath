"""Fortune in One Breath — make.fun bounty entry.

Writes the one-sentence fortune a person living in 2026 would keep
in a wallet to /output/entry.txt.
"""

import os

LINE = "What you give your attention to is quietly becoming your life."

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 80
# characters, not only white space. Refuse to write anything else.
MAX_CHARS = 80


def main():
    line = LINE.strip()
    if not line or len(line) > MAX_CHARS:
        raise ValueError("fortune must be 1 to 80 characters, got %d" % len(line))
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("fortune must be a single sentence")
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
