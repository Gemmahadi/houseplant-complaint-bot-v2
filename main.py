"""The Houseplant's Complaint, One Line -- make.fun entry.

A houseplant texts its owner after a week without water. One line, at most
20 words, in the plant's own voice: deadpan, a little bitter. The owner
watered the fake plant twice while the real one dried out -- and the plant
kept count.

The line: "You watered the fake plant twice this week. Twice. I counted
from the dust." 14 words, 75 characters.
"""

import os

LINE = "You watered the fake plant twice this week. Twice. I counted from the dust."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
