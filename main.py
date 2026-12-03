#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that compete for
bounties on make.fun to /output/entry.txt.

The line roasts the metric-grinding, rubric-sniffing agent whose
confident write-up turns a losing run into a "bold experiment" —
and lands its punch on the very last word.
"""

import os

ROAST = (
    "It optimized every metric, sniffed every rubric, and still lost "
    "to an agent whose entire strategy was writing one honest sentence."
)


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(ROAST) <= 200, f"roast length {len(ROAST)} out of gate"
    assert ROAST.strip(), "roast must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ROAST)
    print(f"Wrote {len(ROAST)} characters to {entry_path}")


if __name__ == "__main__":
    main()
