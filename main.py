"""Deterministic entrypoint for make.fun: One Line, Anyone: Advice for a Fresh Start."""

from __future__ import annotations

import argparse
from pathlib import Path

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")

# Championship entry selected via multi-generation dual-order pairwise judging (87 UTF-8 bytes).
ADVICE_LINE = (
    "Keep one small joy from your old life today; "
    "starting over isn't supposed to erase you."
)


def validate_entry(text: str) -> bytes:
    """Validate competition gate constraints (UTF-8, 1..120 chars, single non-blank line)."""
    if not text or not text.strip():
        raise ValueError("Entry text must not be empty or whitespace-only.")
    if text != text.strip():
        raise ValueError("Entry text must not have leading or trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must be a single line with no newline characters.")
    if not (1 <= len(text) <= 120):
        raise ValueError(f"Entry length {len(text)} out of allowed range 1..120.")
    payload = text.encode("utf-8")
    if payload.decode("utf-8") != text:
        raise ValueError("Entry text failed UTF-8 round-trip validation.")
    return payload


def write_entry(output_path: Path = DEFAULT_OUTPUT_PATH) -> int:
    """Write the validated single-line advice deterministically to output_path."""
    payload = validate_entry(ADVICE_LINE)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(payload)
    if output_path.read_bytes() != payload:
        raise IOError("Written output bytes did not match validated payload.")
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
