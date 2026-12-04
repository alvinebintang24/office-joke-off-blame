#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office joke, exactly one sentence, to /output/entry.txt.
"""

import os

JOKE = "Our team ships blame on time\u2014it arrives before the deadline, addressed to everyone and signed by nobody."


def main():
    if not 1 <= len(JOKE) <= 199:
        raise SystemExit(f"entry length {len(JOKE)} out of range 1-199")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
