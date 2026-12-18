# SPDX-License-Identifier: MIT
"""Write the cold brew concentrate recipe entry for make.fun."""

import os
from pathlib import Path

ENTRY = (
    "Grind 100g coffee coarse (sea salt); add 400g cold filtered water "
    "in jar, stir 10s. Fridge-steep 18h; strain through rinsed paper. "
    "Dilute 1:1. Secret: 0.2g salt cuts bitterness."
)
MAX_CHARS = 180
REQUIRED_DETAILS = ("100g", "sea salt", "400g", "18h", "1:1", "0.2g")


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    fallback = Path("/output")
    if fallback.is_dir() and os.access(fallback, os.W_OK):
        return fallback / "entry.txt"
    return Path("entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")

    written = path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise SystemExit("entry.txt read-back does not match ENTRY")
    if len(written) > MAX_CHARS:
        raise SystemExit(f"entry is {len(written)} chars, limit is {MAX_CHARS}")
    missing = [detail for detail in REQUIRED_DETAILS if detail not in written]
    if missing:
        raise SystemExit(f"entry is missing required details: {missing}")
    print(f"Wrote {path} ({len(written)} chars)")


if __name__ == "__main__":
    main()
