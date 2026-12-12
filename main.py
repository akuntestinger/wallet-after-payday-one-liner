#!/usr/bin/env python3
"""Entry for make.fun: Your Wallet the Day After Payday: One Honest Line.

Writes one line, in the wallet's own voice, to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness.
"""

import os

ENTRY = (
    'For six hours I was rich. Then you told eight coworkers "I got this," '
    "ordered $19 cocktails, and left me $6 for the bus and a $214 receipt "
    "you'll call generosity."
)


def check_entry(text: str) -> str:
    # The gate accepts 1..200 characters on a single line; fail loudly
    # here rather than silently handing the judge an invalid entry.
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1..200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main() -> None:
    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets the
    # same program be smoke-tested locally without touching /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    created = not os.path.isdir(output_dir)
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    if created:
        os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(check_entry(ENTRY))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
