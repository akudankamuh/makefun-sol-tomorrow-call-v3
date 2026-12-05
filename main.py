#!/usr/bin/env python3
"""Print the SOL Tomorrow call exactly as written in call.txt."""

import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "call.txt"), encoding="utf-8") as f:
        text = f.read().strip()
    print(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        path = os.path.join(out_dir, "call.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
