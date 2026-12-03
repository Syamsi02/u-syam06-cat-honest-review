"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's honest review of its human to /output/entry.txt.
Pure Python 3.13 standard library, no input data, deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "Five stars for the warm laptop bed, zero for the 3am zoomies curfew "
    "\u2014 I pay rent in shed hair and he shuts the door."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, must be 1-120"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip() == text, "entry must not be only white space"
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
