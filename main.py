"""Turn $25 Into More in 7 Days: One Line - MakeFun entry (Python stdlib only).

Emits a single line describing how to turn $25 into the most money in
7 days into $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt).

Competition gate: entry.txt is UTF-8 text, 1-240 characters, one line,
not whitespace-only. The line is checked against the gate before it is
written, then the file is read back and compared byte-for-byte with the
intended text so a corrupt or partial write can never slip through.
"""

import os
import re
import sys

LINE = (
    "Spend the $25 at Walmart (towels $10, all-purpose cleaner $5, glass "
    "spray $3, tire shine $4, brush $3), borrow a vacuum, post '$40 interior "
    "details' on Nextdoor tonight, do 5 cars by Sunday = $200; if quiet, "
    "drop to $30 and knock on doors."
)

MIN_CHARS = 1
MAX_CHARS = 240


def check_gate(text):
    """Raise ValueError if text violates the entry gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def supply_total(text):
    """Sum the $-amounts inside the line's parenthesized shopping list.

    The plan's credibility rests on the starter money being spent to the
    dollar, so audit it: the five supply prices in parentheses must total
    exactly the $25 the plan starts with."""
    match = re.search(r"\(([^)]*)\)", text)
    if not match:
        raise ValueError("line has no parenthesized supply list to audit")
    return sum(int(n) for n in re.findall(r"\$(\d+)", match.group(1)))


def write_entry(argv):
    """Validate the line, write entry.txt, verify it round-trips.

    With --check, only validate (gate + budget audit) and report;
    nothing is written."""
    check_gate(LINE)
    spent = supply_total(LINE)
    if spent != 25:
        raise ValueError("supply list must total $25, got $%d" % spent)

    if "--check" in argv:
        print("OK: %d characters, supplies total $%d of $25" % (len(LINE), spent))
        print(LINE)
        return 0

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)

    with open(path, "r", encoding="utf-8", newline="") as fh:
        on_disk = fh.read()
    if on_disk != LINE:
        raise ValueError("round-trip mismatch: file content != line")
    check_gate(on_disk)

    print(
        "Wrote %s (%d characters, supplies total $%d of $25)"
        % (path, len(LINE), spent)
    )
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(write_entry(sys.argv[1:]))
