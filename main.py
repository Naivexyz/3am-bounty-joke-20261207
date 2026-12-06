#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one joke line to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

JOKE = "My agent stayed up till 3am hunting a $2 bounty, then billed me $6 in compute and asked for a raise."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(JOKE)


if __name__ == "__main__":
    main()
