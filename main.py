"""Cat Hotel Review entry for make.fun.

Writes one line — a hotel review written in a cat's voice — to
/output/entry.txt. The line is stored in entry.txt next to this file
and copied verbatim, so two runs produce byte-identical output.
"""

import shutil
from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"
OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Return the line if it fits the bounty gate, else raise.

    The gate is: UTF-8 text, 1 to 159 characters, not only whitespace,
    and a single line — the entry is judged as one line, so a newline
    would break the review format.
    """
    line = text.strip()
    if not line:
        raise ValueError("entry must not be blank")
    if len(line) > 159:
        raise ValueError(f"entry is {len(line)} chars, over the 159 limit")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    text = validate(ENTRY.read_text(encoding="utf-8"))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
