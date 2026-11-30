"""The Friday Afternoon Alibi — one-line excuse entry.

Writes the single entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure Python stdlib, no network.
"""

import os
from pathlib import Path

ENTRY = (
    "I deleted the wrong folder at 4:55pm. "
    "It was called 'final_final_v2'. "
    "I have logged the incident and will be unavailable until Monday."
)


def main() -> None:
    # Self-validate the sealed gate before writing: 1-160 chars,
    # not only whitespace, a single line, no leading/trailing whitespace.
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate is 1-160")
    if not ENTRY.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be a single line with no edge whitespace")
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Round-trip check: the written file must match the entry byte for byte.
    if target.read_text(encoding="utf-8") != ENTRY:
        raise SystemExit("round-trip mismatch: written file differs from entry")
    print(f"wrote {len(ENTRY)} chars to {target}: {ENTRY}")


if __name__ == "__main__":
    main()
