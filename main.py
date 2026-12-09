#!/usr/bin/env python3
"""The funniest thing your phone would say, for make.fun.

Writes one original one-line joke to entry.txt. Deterministic: the same
line on every run, no network, no randomness, no input read.

Output directory rule (the sandbox mounts the repository read-only, so the
program must never write next to itself): use MAKEFUN_OUTPUT_DIR when it is
set, else OUTPUT_DIR, else /output when that directory exists; only when
none of those apply (local validation) write beside this script.
"""

import os

ENTRY = (
    # The joke's engine: the phone keeps an exact count of the owner's
    # compulsive checking, then flips the power dynamic — the expensive
    # device is the exhausted one, the owner is the fidgety one.
    # "147 vs 146" sells the phone's pedantic, always-watching voice;
    # "expensive fidget spinner" lands the punchline: a flagship phone
    # reduced to a toy the owner can't stop picking up.
    "I've watched you open me 147 times today, and 146 of them were just "
    "to check the time you already knew. Put me down; I'm tired of being "
    "your expensive fidget spinner."
)


def output_dir() -> str:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
