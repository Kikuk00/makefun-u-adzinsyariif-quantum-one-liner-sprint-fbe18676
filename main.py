"""Quantum One-Liner Sprint entry.

Writes exactly one funny line (1-280 chars) about entanglement,
spoken in first person about a quantum computer, to
$MAKEFUN_OUTPUT_DIR/entry.txt.

Python 3.13, standard library only.
"""

ENTRY = (
    "I tried to ghost my quantum computer, but we're entangled \u2014 "
    "every time I ignore it, it instantly knows, and honestly, that's "
    "the healthiest relationship I've ever had."
)

# Gate: a single line of 1-280 characters, no newline inside.
assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
assert "\n" not in ENTRY, "entry must be a single line"
assert ENTRY.strip(), "entry must not be only whitespace"

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """$MAKEFUN_OUTPUT_DIR, else /output, else ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if Path("/output").exists() or os.access("/", os.W_OK):
        return Path("/output")
    return Path("./output")


def main() -> None:
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
