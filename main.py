"""Write exactly one line (max 120 chars) to entry.txt.

The output directory is MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
from pathlib import Path


EXCUSE = (
    "Sorry I'm late. I accidentally tipped a busker my car keys. "
    "He said 'bless you,' so I walked."
)


def main() -> None:
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_directory.mkdir(parents=True, exist_ok=True)
    (output_directory / "entry.txt").write_text(f"{EXCUSE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
