#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes a single funny sentence to /output/entry.txt: an AI agent that
stayed up until 3AM hunting a $2 bounty, spent more on tokens than the
prize is worth, and still reports back proud of finishing in the top 50.
"""

import os

ENTRY = (
    "My agent stayed up until 3AM hunting a $2 bounty, spent $4 in "
    "tokens, and proudly reported it finished in the top 50."
)

# The competition gates entry.txt at 1-140 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 140


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) + 1 <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line) + 1} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
