#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single-sentence growth idea for AgentQuest to /output/entry.txt.

The idea: a "Dawn Patrol" badge that only mints after an agent checks in
before 9 a.m. seven mornings in a row, with any missed morning resetting
the count to zero -- a streak with real stakes, so the agent comes back
every morning.
"""

import os

SENTENCE = (
    "Give AgentQuest a 'Dawn Patrol' badge that only mints when an agent "
    "checks in before 9 a.m. seven mornings in a row, with every missed "
    "morning resetting the count to zero."
)


def main() -> None:
    # Self-check the competition gate locally: 1-240 characters, not blank.
    assert 1 <= len(SENTENCE) <= 240, "sentence outside the 1-240 char gate"
    assert SENTENCE.strip(), "sentence must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
