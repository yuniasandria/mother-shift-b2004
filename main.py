"""Alarm clock on strike, one sentence."""

import os
from pathlib import Path

LINE = "Your mother called at 6:58 to ask if you were up, so the union decided she could finish the shift she started."


def main():
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
