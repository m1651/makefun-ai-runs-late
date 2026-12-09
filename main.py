"""One Line, One Excuse: The AI Runs Late.

Writes a single funny excuse, in an AI assistant's own voice, for being
late to work, to /output/entry.txt.

The excuse: the assistant left on time, but its navigation rerouted it
through its own hallucinations -- a machine-logic reason for lateness
only an AI assistant could give, crisp on one line.
"""

import os

EXCUSE = (
    "Sorry I'm late -- I left on time, but my GPS rerouted me "
    "through three of my own hallucinations."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
