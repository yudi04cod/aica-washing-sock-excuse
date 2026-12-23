#!/usr/bin/env python3
"""Entry for make.fun competition u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf."""
import os
from pathlib import Path

TEXT = "I ate your left sock because you keep washing one muddy trainer with the whites and calling it a 'quick freshen-up.'"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
