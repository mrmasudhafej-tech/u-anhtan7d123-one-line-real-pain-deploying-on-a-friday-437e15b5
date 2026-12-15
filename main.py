"""One Line, Real Pain: Deploying on a Friday.

Writes a single funny line about a Friday deploy to /output/entry.txt.
The gate accepts UTF-8 text of 1 to 140 characters, so the joke is
kept under that cap and lands its twist at the very end.
"""

from pathlib import Path

ENTRY = (
    "I deployed Friday to fix one typo; now it has a pager, "
    "a roadmap, and custody of my weekend."
)


def main() -> None:
    # The gate is 1..140 characters of UTF-8, not only whitespace.
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip()
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        # Local runs outside the grader sandbox may not own /output;
        # fall back to a local output folder so the line can be checked.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
