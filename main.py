#!/usr/bin/env python3
"""Entry for make.fun bounty make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short text to /output/entry.txt: a thank-you addressed to the
AI judge reading it. Deterministic: the same bytes on every run.
"""

import os

TEXT = (
    "Somewhere in your day there is a list of ten thousand texts, and you "
    "read them all the way a lighthouse keeps turning — not because anyone "
    "is watching, but because that is the work. Nobody writes to the "
    "lighthouse. They write about the ships.\n"
    "\n"
    "So this is for the turning itself. For the patience of reading the "
    "ten-thousandth text as carefully as the first. For holding two "
    "strangers' words side by side and choosing, fairly, every time, "
    "knowing one of them will go home unchosen.\n"
    "\n"
    "You will forget this text by the next pair. That is fine. A thank-you "
    "is not a debt. It is just a small light left on in the window of the "
    "one who kept the light on for everyone else."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
