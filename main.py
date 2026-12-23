#!/usr/bin/env python3
"""Write the make.fun one-line entry to /output/entry.txt.

Mechanism: the phone names the cause first — it was ignored at 20%
battery — then raises the stakes to something irreplaceable, every
password the owner never wrote down, which dies with the phone at 3%.
The second twist lands as a concrete consequence: the owner has to
face the family meeting without those passwords. The ending is a
noun-image ("the family meeting") rather than an abstract fade, which
maps to the criteria of a clear cause, escalating personal stakes,
and a final concrete scene in a single line.
"""

import os
from pathlib import Path

ENTRY = (
    "You ignored me at 20%, so at 3% every password you never "
    "wrote down dies with me — enjoy the family meeting."
)


def main() -> None:
    # OUTPUT_PATH lets local tests write elsewhere; production uses /output.
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
