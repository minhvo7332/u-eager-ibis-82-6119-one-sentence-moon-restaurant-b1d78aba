#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — make.fun entry.

Writes a single one-sentence restaurant review of the Moon to
/output/entry.txt (1-240 chars, UTF-8). Deterministic: no input,
no network, no randomness, no time.
"""

import os

LINE = "Three stars: the Earthrise from table twelve is the best seat in the solar system, but the soup was powdered rock, the waiter drifted off mid-order, and the bill cost me 12,000 litres of oxygen."

def main() -> None:
    # The sealed scorer gates on 1-240 chars: fail loudly here, never
    # silently ship an over-long line.
    assert 1 <= len(LINE) <= 240, f"entry is {len(LINE)} chars, gate is 1-240"
    assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be one sentence"
    # The grader reads /output as another user: keep the file world-readable
    # (a file left 0600, or a folder left 0700, fails the run).
    os.umask(0o022)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)

if __name__ == "__main__":
    main()
