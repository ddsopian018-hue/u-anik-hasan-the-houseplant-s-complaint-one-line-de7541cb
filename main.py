"""A houseplant files its complaint in a single deadpan line.

The plant watched the whole household get watered except itself:
the kettle, the shower, the dog's bowl. Seven days on, all that is
left of its leaves is a rumour. Pure standard library, no network,
no fixed paths — the output folder comes from the environment.
"""

import os
from pathlib import Path

COMPLAINT = (
    "You filled the kettle, ran the shower, watered the dog's bowl. "
    "Day seven, my leaves are just a rumour."
)

# Output contract: exactly one line, 102 characters, 19 words.


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(COMPLAINT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
