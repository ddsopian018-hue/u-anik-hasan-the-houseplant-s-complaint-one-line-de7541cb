"""The Houseplant's Complaint, One Line.

Writes the plant's single text message to entry.txt in the directory
named by MAKEFUN_OUTPUT_DIR (the grader's /output). Pure stdlib, no
network, no absolute paths.
"""

import os

# Hinge: water went everywhere in the house this week except into the pot.
LINE = (
    "You filled the kettle, ran the shower, watered the dog's bowl. "
    "Day seven, my leaves are just a rumour."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
