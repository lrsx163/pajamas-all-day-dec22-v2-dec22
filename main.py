"""Write the one-line pajama-day excuse to /output/entry.txt.

Gate: exactly one line, 1-200 characters. ENTRY is 129 characters.
"""

import os

ENTRY = (
    "The courier saw me in pajamas at noon, whispered 'same,' and now "
    "we're basically a union \u2014 changing into pants would be scabbing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
