"""Write one bold, checkable prediction about Bitcoin and AI in 2027.

Pure stdlib; writes a single line of at most 180 characters to entry.txt
inside MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

PREDICTION = (
    "By 31 Dec 2027, autonomous AI agents will hold 2% of all bitcoin "
    "in self-custody and BTC will close the year above $300,000."
)

MAX_CHARS = 180


def validate_line(line: str) -> str:
    """Return the line if it is a single line within the char limit."""
    assert "\n" not in line, "prediction must be a single line"
    assert len(line) <= MAX_CHARS, f"prediction too long: {len(line)} chars"
    return line


assert len(PREDICTION) <= MAX_CHARS, f"prediction too long: {len(PREDICTION)} chars"


def main() -> None:
    line = validate_line(PREDICTION)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
