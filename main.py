#!/usr/bin/env python3
"""Write one excuse for missing a 9 AM call to /output/entry.txt.

Revision: "picked the dentist" read as a deliberate skip, which is harder
to forgive. "Mixed up my two 9:00s and sat in" keeps the same irreversible
collateral (one molar, gone by 9:43) as an accidental calendar mix-up --
the self-incriminating pattern that wins excuse competitions -- and uses
116 of the 120 characters: named person, two precise times, flat close.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry Dan, I mixed up my two 9:00s and sat in the dentist's chair; "
    "by 9:43 I was one molar lighter. Still no update."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
