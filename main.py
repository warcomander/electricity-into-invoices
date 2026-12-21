#!/usr/bin/env python3
"""Write the AI-stocks-versus-Bitcoin one-liner to the output file.

The call: both sides burn electricity, but AI stocks convert it into
invoices companies must pay, while Bitcoin converts it into a ledger
nobody must buy. Necessity beats optionality over the next 12 months.
"""

import os
import sys

ENTRY = (
    "AI stocks will outperform Bitcoin over the next 12 months: "
    "they turn electricity into invoices companies must pay; "
    "Bitcoin turns it into a ledger nobody must buy."
)


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 180:
        print(f"entry is {len(ENTRY)} characters; limit is 180", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
