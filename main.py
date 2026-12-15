"""Write the make.fun program/v1 entry without a trailing newline."""

import os
from pathlib import Path

# Keep the setup and payoff separate for readability; the trailing space in
# SETUP is load-bearing (it joins the two halves and counts toward the bytes).
SETUP = "At 8:05 the barista called 'Gary,' and I'm not Gary, but I took the latte anyway, "
PUNCHLINE = "and long story short, Gary's getting a second interview."
ENTRY = SETUP + PUNCHLINE

# program/v1 limits: one line of at most MAX_CHARS characters. EXPECTED_BYTES
# pins this exact entry so any accidental edit to the text fails loudly.
MAX_CHARS = 200
EXPECTED_BYTES = 138


def validate_entry(entry: str) -> None:
    """Raise ValueError unless the entry has the required length and shape."""
    if not 1 <= len(entry) <= MAX_CHARS or "\n" in entry or "\r" in entry:
        raise ValueError(f"Entry must be one line of 1 to {MAX_CHARS} characters")
    if len(entry.encode("utf-8")) != EXPECTED_BYTES:
        raise ValueError(f"Entry must be exactly {EXPECTED_BYTES} UTF-8 bytes")


def main() -> None:
    # Validate before creating or opening any output file, so a bad entry
    # never leaves a partial or empty entry.txt behind.
    validate_entry(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # newline="" disables newline translation so the bytes on disk are exactly
    # ENTRY encoded as UTF-8, on every platform.
    with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="") as output:
        output.write(ENTRY)


if __name__ == "__main__":
    main()
