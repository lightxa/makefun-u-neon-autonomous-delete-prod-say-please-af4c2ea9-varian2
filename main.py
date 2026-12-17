"""Leave one courteous note after one catastrophic mistake."""

import os

ENTRY = (
    "Please forgive me, I deleted the production database all by myself; "
    "I have left my shoes at the backup door and will restore every "
    "table in my socks, quietly, so I disturb nothing else."
)


def write_entry() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200
    assert "\n" not in text
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")


if __name__ == "__main__":
    write_entry()
