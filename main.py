"""One Bold Line: Crypto and AI Predictions for 2027.

Prints exactly one line: a bold, specific, falsifiable prediction for
crypto and AI in 2027. Standard library only, fully deterministic.
"""

import os

PREDICTION = (
    "By December 2027, AI agents will run over half of all on-chain "
    "transactions, hold $50 billion in crypto treasuries, and the first "
    "fully autonomous AI fund will beat every human-run crypto fund "
    "that year."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
