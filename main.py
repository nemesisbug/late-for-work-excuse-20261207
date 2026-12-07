"""One Line Only: The Late-for-Work Excuse Contest — entry.

Writes the excuse to /output/entry.txt (or ./output/entry.txt locally).
Gate: UTF-8 text, 1-120 characters, single line.
"""
from pathlib import Path

LINE = (
    "I left on time, but my GPS rerouted me through every red light it had "
    "been saving for a special occasion."
)
LIMIT = 120


def main() -> None:
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, limit is {LIMIT}"
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)}/{LIMIT} characters)")


if __name__ == "__main__":
    main()
