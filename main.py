"""Drama Queen Houseplant — make.fun entry.

The entry is a single line in the voice of a real houseplant that has
not been watered, watching its owner faithfully water the plastic plant
beside it every Sunday. The betrayal is specific and concrete — not a
generic complaint about being thirsty — and the plant answers it with
wounded dignity and deadpan applause instead of begging.
"""

import os
from pathlib import Path

LINE = "You water the plastic plant beside me every Sunday, and I sit here — real, dying — applauding your consistency."

OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
