"""Write one Wi-Fi password one-liner to entry.txt.

The joke: a password picked to be unguessable turns out to be unguessable
even to the person who picked it. Setup in the first clause, snap in the last.
The anniversary does the work: it is the one date the owner is likeliest to
forget, now guarding the thing the household uses every day.
"""

import os
from pathlib import Path

JOKE = (
    "I changed the Wi-Fi password to something unguessable: my wedding "
    "anniversary. Nobody's cracked it \u2014 including me."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
