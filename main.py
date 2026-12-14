"""The Honest Excuse — make.fun bounty entry.

Writes one line (gate: 1-280 chars) to /output/entry.txt: the excuse
someone gives their boss for missing a deadline, honest in a way that
is slightly too honest to be safe.
"""

import os

LINE = (
    "I wasn't blocked, just embarrassed: the task took an hour, "
    "but admitting I'd forgotten it until Friday took the whole week."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
