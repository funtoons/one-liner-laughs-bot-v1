"""One-Liner Laughs entry.

Writes a single one-line joke to /output/entry.txt.

Deterministic and offline: standard library only, no randomness, no
network access, no timestamps, no file paths in the output. Running the
program twice produces byte-identical output.
"""

import os

ENTRY = "My password manager forgot my master password, so now it emails me daily reminders I can't open without the password it forgot."


def main():
    # Gate: the entry must be 1-200 characters of non-whitespace text.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry out of gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
