"""Emit a single birthday-forgetting excuse for the make.fun gate."""

import os
from pathlib import Path

# The joke: the reminder worked perfectly; the person reading it treated
# their own warning like somebody else's spam notification.
APOLOGY = (
    "I set a reminder called 'DON'T FORGET THEIR BIRTHDAY,' saw it pop up, "
    "thought 'wow, they must be important to someone,' and cleared it like spam."
)

MAX_CHARS = 200


def deliver() -> None:
    if not 1 <= len(APOLOGY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(APOLOGY)} chars, limit is {MAX_CHARS}")
    if "\n" in APOLOGY:
        raise ValueError("entry must stay on one line")
    target_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(APOLOGY, encoding="utf-8")
    print(len(APOLOGY))


if __name__ == "__main__":
    deliver()
