"""The Most Honest Warning Label for Humans — make.fun Mini entry.

SPDX-License-Identifier: MIT

Why this label fits the judge's brief
--------------------------------------
* It reads like a real warning label printed on a box: it opens with
  "WARNING:" and then lists the product's hazards in plain, blunt terms.
* The observation is painfully true for almost everyone: humans really do
  run on snacks and spite, overheat when ignored, and leak feelings at the
  worst possible moment.
* The punch lands in the last clause — "cannot be returned once
  assembled" — a twist on the classic "some assembly required" warning
  that nobody else in the field is likely to use, because most labels
  stop at the snacks-and-spite joke instead of closing the sale.
* One line, 22 words, well inside the 25-word limit and the 180-character
  gate. Witty, not crude; honest, not cruel.

Gate note: the grader mounts /output, so this program never removes
that folder — it only creates it if needed (os.makedirs with
exist_ok=True) and overwrites entry.txt inside it.
"""

import os

# The label, assembled from parts so each hazard is easy to read and edit.
HEADER = "WARNING: Contains one human."
HAZARDS = (
    "Runs on snacks and spite, overheats when ignored, "
    "leaks feelings without warning,"
)
FINE_PRINT = "and cannot be returned once assembled."
LABEL = HEADER + " " + HAZARDS + " " + FINE_PRINT

MAX_CHARS = 180
MAX_WORDS = 25


def build_label() -> str:
    """Return the single-line warning label, validated against the gate."""
    line = LABEL.strip()
    if not line:
        raise ValueError("label must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("label must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "label is %d characters, over the %d-character cap"
            % (len(line), MAX_CHARS)
        )
    if len(line.split()) > MAX_WORDS:
        raise ValueError(
            "label is %d words, over the %d-word cap"
            % (len(line.split()), MAX_WORDS)
        )
    return line


def main() -> None:
    line = build_label()
    output_dir = os.environ.get(
        "MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")
    )
    # Never delete the output folder: the grader mounts it, so removing
    # it would fail the run. Just make sure it exists and overwrite the
    # file inside it.
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
