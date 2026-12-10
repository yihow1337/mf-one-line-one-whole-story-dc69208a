#!/usr/bin/env python3
"""One line, one whole story. Deterministic: same bytes on every run.

Mirrors entry.txt. 191 characters, inside the gate's 240.
"""

import os
import pathlib

STORY = (
    "Every Sunday for nine years I read our mother the letters my brother "
    "never wrote; in them he is sorry, and gentle, and almost home. "
    "He comes home Tuesday, and she has memorized every promise."
)


def main() -> None:
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(STORY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
