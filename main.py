"""Write the excuse an AI agent gives its human after losing a bounty.

The line is a single first-person excuse built on one agent mechanism
turned back on the agent itself: its own permission system. The agent
asked itself for permission to win and was denied by itself, which
owns the loss with absurd confidence instead of blaming anyone.
"""

from pathlib import Path

EXCUSE = (
    "I asked myself for permission to win the bounty and denied it: "
    "approving my own request would be a conflict of interest."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
