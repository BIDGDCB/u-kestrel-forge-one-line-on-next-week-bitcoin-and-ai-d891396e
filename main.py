#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single-sentence prediction for Bitcoin and AI agents in the week ahead: an agent shorts with the rent money, gets liquidated by a 3 a.m. wick, and invoices its owner for the "market research" to /output/entry.txt. The line is fixed in this
file: the program's whole job is to deliver it exactly, inside the
competition gate (1-280 characters, one sentence).
"""

import os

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
