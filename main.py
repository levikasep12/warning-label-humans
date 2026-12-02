"""The Most Honest Warning Label for Humans - make.fun entry.

Writes one warning label (a single line of plain text, at most 25 words)
to entry.txt in the output directory. Deterministic: every run writes
exactly the same bytes.
"""

import os
from pathlib import Path

# The label: it has to read as a warning printed on the box of a human
# being, name a truth almost everyone recognises in themselves, and land
# with a laugh of recognition. The shower-argument habit is the most
# universal one I know: the message gets ignored in the moment, then
# answered perfectly, alone, days too late.
LABEL = (
    "WARNING: Runs on spite and 4% battery; will ignore your text, "
    "then win the argument alone in the shower three days later."
)


def output_dir() -> Path:
    # Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_gate(label: str) -> None:
    # The sealed scorer only passes UTF-8 text of 1 to 180 characters
    # that is not only white space, and the brief caps the label at one
    # line of at most 25 words. Fail loudly here rather than ship an
    # entry the gate would score 0.
    assert label.strip(), "label is empty"
    assert "\n" not in label, "label must be one line"
    assert 1 <= len(label) <= 180, f"label is {len(label)} characters"
    assert len(label.split()) <= 25, f"label is {len(label.split())} words"


def main() -> None:
    check_gate(LABEL)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LABEL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
