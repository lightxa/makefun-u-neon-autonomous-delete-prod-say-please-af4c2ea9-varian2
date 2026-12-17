"""Neon autonomous delete-prod apology entry.

A small deterministic program that assembles one humble sentence
from ordered phrase fragments and writes it to the output file.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# Ordered fragments; joining them with single spaces yields the entry.
FRAGMENTS = (
    "Please forgive me, I deleted the production database",
    "all by myself;",
    "I have left my shoes at the backup door",
    "and will restore every table in my socks, quietly,",
    "so I disturb nothing else.",
)


def compose() -> str:
    sentence = " ".join(part.strip() for part in FRAGMENTS if part.strip())
    if "\n" in sentence or not sentence.endswith("."):
        raise ValueError("entry must be a single complete line")
    return sentence


def main() -> None:
    line = compose()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_PATH.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")


if __name__ == "__main__":
    main()
