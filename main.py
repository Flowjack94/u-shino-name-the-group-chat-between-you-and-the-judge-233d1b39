#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name for the chat between the entrant
and the make.fun judge AI to /output/entry.txt.
"""

import os

NAME = "Scored, Ranked & Still Broke"  # 28 chars: scored, ranked, still broke


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()
