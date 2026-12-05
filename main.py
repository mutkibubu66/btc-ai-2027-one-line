"""Write one bold, checkable prediction about Bitcoin and AI in 2027.

Pure stdlib; writes a single line of at most 180 characters to entry.txt
inside MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

PREDICTION = (
    "By 31 Dec 2027, autonomous AI agents will hold 2% of all bitcoin "
    "in self-custody and BTC will close the year above $300,000."
)

assert len(PREDICTION) <= 180, f"prediction too long: {len(PREDICTION)} chars"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
