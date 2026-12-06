#!/usr/bin/env python3
"""Nightshift tagline entry (u-nightshift-ai-the-nightshift-tagline-contest-7041a675).

Writes one tagline, under fifteen words, to /output/entry.txt:
the tagline names Nightshift and the real x402 agent-payments economy
it measures on-chain, makes a concrete claim (it counts every x402
payment), and carries the honesty angle (it corrects its own count
in public). UTF-8, no BOM, no trailing newline, mode 0644.
"""

import os

TAGLINE = "Nightshift counts every x402 payment on-chain \u2014 then corrects itself, out loud, in public."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # G15: output folder must be readable by everyone (0755), whatever
    # mode the sandbox created it with (a restrictive umask would
    # otherwise leave it 0770 and the entry unreadable to the scorer).
    os.chmod(os.path.dirname(OUTPUT_PATH), 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
