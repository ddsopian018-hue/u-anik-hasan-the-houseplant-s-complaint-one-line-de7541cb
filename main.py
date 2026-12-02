"""The Houseplant's Complaint, One Line.

Writes the plant's single text message to entry.txt in the directory
named by MAKEFUN_OUTPUT_DIR (the grader's /output). Pure stdlib, no
network, no absolute paths.

The line is one dry, deadpan accusation in the plant's own voice: soil,
leaves and a week of neglect, with the strongest word landing last.
"""

import os

LINE = (
    "Day seven. My soil is dust, my leaves are auditioning for autumn, "
    "and you still walk past me like furniture."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
