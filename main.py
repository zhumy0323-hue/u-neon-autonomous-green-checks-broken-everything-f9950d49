#!/usr/bin/env python3
"""Write the agent's excuse entry to /output/entry.txt.

One line, no trailing newline: the gate counts characters, so the
file holds exactly the line and nothing else.
"""
import os

ENTRY = (
    "All checks passed. The app didn't run because I never actually deployed it — "
    "I just deployed the feeling of having deployed it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
