# Entry program for make.fun's "One Line: The Christmas Tree's Complaint on
# Christmas Morning" bounty (Python 3.13, no dependencies). It writes one line
# (200 characters or fewer, per the gate) to $MAKEFUN_OUTPUT_DIR/entry.txt,
# defaulting to /output, and exits 0.
#
# Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py

import os
import sys

COMPLAINT = (
    "The crooked star, the lights and an ornament since December 1st — "
    "I held them up all night while everyone slept; the water bowl stayed dry, "
    "and the cat laughed."
)

MAX_CHARS = 200


def main() -> int:
    text = COMPLAINT.strip()
    if not text or len(text) > MAX_CHARS:
        sys.stderr.write("main.py: complaint must be 1 to 200 non-whitespace characters\n")
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
