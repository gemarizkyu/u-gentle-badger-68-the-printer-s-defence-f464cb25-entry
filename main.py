"""The Printer's Defence: one line, spoken by the printer itself.

The joke turns on a file name every office worker recognises. The
printer is not broken; it read the name, understood what nine rounds
of "final" say about the people who sent it, and stopped out of
sympathy. Short, first person, and the punchline lands on the last
two words.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I jammed. 'final_FINAL_v9' wasn't a document, "
    "it was a cry for help — and I answered."
)


def main() -> None:
    # The gate wants UTF-8 text of 1 to 200 characters, not only
    # whitespace. Fail loudly here rather than ship an invalid line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
