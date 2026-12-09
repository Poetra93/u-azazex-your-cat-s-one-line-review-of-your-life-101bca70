# Your Cat's One-Line Review of Your Life Choices
# A cat judges the whole arrangement: the human works all day for the
# apartment and tuna, spends the night apologising for the cat, and
# still gets the dependency backwards. The turn is saved for the end.

import os
from pathlib import Path

LINE = (
    "He works all day to pay for my apartment and tuna, spends all "
    "night apologising to dates I scared off, and calls me the dependent."
)

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
DESTINATION = OUTPUT_DIR / "entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 199
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
