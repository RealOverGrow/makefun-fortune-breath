"""Fortune in One Breath — make.fun entry.

Writes one original fortune, a single line, to the output file.
"""

import os

FORTUNE = (
    "The luck you've been chasing has been chasing you too — "
    "stop, turn around, and let it catch you before the year ends."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORTUNE + "\n")


if __name__ == "__main__":
    main()
