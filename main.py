"""A clock files its own incident report after a morning flight.

The comedy here is physical rather than verbal: the alarm did ring,
the owner answered with aviation, and the poor clock woke up facing
the wrong day. Instead of blaming a button or begging a boss, the
clock treats its own scattered hands as evidence and politely asks
the reader to excuse the man who launched it across the bedroom.
That little act of loyalty, believing the landing over the schedule,
is the whole character of the note in one breathless sentence.
"""

import os
from pathlib import Path

# One sentence, three beats: the ring, the throw, the loyal landing.
# The clock never accuses its owner; it simply reports where it fell
# and treats that landing as the truest time it has ever told.
LINE = (
    "Please excuse him: I rang at 7, he threw me across the room, "
    "and when I landed my hands pointed at tomorrow, so I believed him."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
