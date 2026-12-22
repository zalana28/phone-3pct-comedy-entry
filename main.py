#!/usr/bin/env python3
"""Your Phone at 3%: A One-Line Comedy Contest entry.

Writes one original funny sentence, spoken by a phone at 3% battery,
to entry.txt in the output directory.
"""

import os
from pathlib import Path

# Revised line: instead of a generic goodbye to the charger, the joke
# turns the phone's last 3% into the missing 3% of a specific unfinished
# task (slides due at nine), so the number in the prompt is the punchline.
LINE = (
    "Tell your boss the slides due at nine were 97% done "
    "— I'm taking the other 3% to the grave."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
