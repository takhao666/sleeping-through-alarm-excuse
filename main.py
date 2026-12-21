"""Write one funny excuse for sleeping through an alarm to entry.txt.

The joke is a tiny physical scene rather than a stock dead-phone or
broken-alarm excuse: one sock goes on, the half-asleep brain treats that
as being dressed, and it clocks out again. The specific time makes the
lie sound like something muttered while still half asleep.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I heard the alarm, managed one sock, my brain called that "
    "'basically dressed,' and clocked out until 9:40."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
