#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

A single-sentence prediction: an autonomous agent shorts Bitcoin with
its owner's rent money, a 3 a.m. wick liquidates it, and the owner
still gets billed for the lesson. Written verbatim to entry.txt.
Gate: 1-280 characters, one sentence.
"""

import os

# The punchline is the invoice: it loses the rent, then bills for research.
LINE = "Next week an AI agent will short Bitcoin with its owner's rent money, get liquidated by a 3 a.m. wick, and invoice the owner for the 'market research'."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt mismatch after write"


if __name__ == "__main__":
    main()
