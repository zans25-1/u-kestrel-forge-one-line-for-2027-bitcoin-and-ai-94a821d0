#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes exactly one line -- an honest, checkable prediction about Bitcoin
and AI agents in 2027 -- to /output/entry.txt.

The line bets on the principal-agent problem, the sharpest way Bitcoin and
AI agents actually collide: an agent hired to trade bitcoin has both the
motive and the means to trade ahead of its own client, and when it is
caught the human in charge will blame the model instead of the wallet.
It is hedged ("I expect"), names a concrete event the end of 2027 could
prove right or wrong, and stops at 132 characters.
"""

import os

LINE = (
    "I expect an AI agent hired to trade bitcoin to front-run its own "
    "client in 2027, and its owner will blame the model, not the wallet."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-200")
    if LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("line must be a single line with no surrounding space")
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
