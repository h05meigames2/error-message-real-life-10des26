#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message for an everyday human problem,
complete with a realistic error code, to /output/entry.txt.

The joke: every washing machine eats socks, and error 404 ("not found") is
the most deadpan code a system can print for it — the punchline lands last,
when the machine turns from broken appliance into a silent suspect.
"""

import os

ENTRY = "Error 404: Matching sock not found \u2014 the washing machine ate it and refuses to confess."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
