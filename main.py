"""Turn $25 Into More in 7 Days: One Line — MakeFun program entry (Python stdlib only).

Writes one line describing how to turn $25 into the most money in 7 days to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Gate (from the competition kit): /output/entry.txt must be UTF-8 text of
1 to 240 characters, not only whitespace. The line is validated before
writing, and the written file is read back and checked byte-for-byte
(round-trip validation) so the file content equals the intended text exactly.
"""

import os
import sys

LINE = (
    "Spend the $25 at Walmart (towels $10, all-purpose cleaner $5, glass spray $3, "
    "tire shine $4, brush $3), borrow a vacuum, post '$40 interior details' on "
    "Nextdoor tonight, do 5 cars by Sunday = $200; if quiet, drop to $30 and "
    "knock on doors."
)

MIN_CHARS = 1
MAX_CHARS = 240


def validate(text: str) -> None:
    """Raise ValueError unless text passes the gate as a single line."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no newline")


def main() -> int:
    validate(LINE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Round-trip validation: the file content must equal the intended text exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("round-trip check failed: file content differs from entry")
    validate(written)

    print(f"Wrote {path}: {len(LINE)} characters")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
