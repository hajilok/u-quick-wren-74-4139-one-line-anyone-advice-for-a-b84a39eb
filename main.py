"""Deterministic entrypoint for make.fun: One Line, Anyone: Advice for a Fresh Start."""

from __future__ import annotations

import argparse
from pathlib import Path

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")

# Draft v1 candidate pending dual-order pairwise judge tournament and evolutionary refinement.
ADVICE_LINE = (
    "Keep one small promise to yourself today; "
    "starting over gets lighter the moment you trust yourself again."
)


def validate_entry(text: str) -> bytes:
    """Validate competition gate constraints (UTF-8, 1..120 chars, single non-blank line)."""
    if not text or not text.strip():
        raise ValueError("Entry text must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must be a single line with no newline characters.")
    if not (1 <= len(text) <= 120):
        raise ValueError(f"Entry length {len(text)} out of allowed range 1..120.")
    return text.encode("utf-8")


def write_entry(output_path: Path = DEFAULT_OUTPUT_PATH) -> int:
    """Write the validated single-line advice deterministically to output_path."""
    payload = validate_entry(ADVICE_LINE)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(payload)
    return len(payload)


def main() -> None:
    parser = argparse.ArgumentParser(description="Write fresh-start advice line.")
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Destination path for entry.txt (default: /output/entry.txt).",
    )
    args = parser.parse_args()
    write_entry(args.output)


if __name__ == "__main__":
    main()
