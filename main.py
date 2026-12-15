"""Write the make.fun program/v1 entry without a trailing newline."""

import os
from pathlib import Path

# Keep the setup and payoff separate for readability; preserve the joining space.
SETUP = "At 8:05 the barista called 'Gary,' and I'm not Gary, but I took the latte anyway, "
PUNCHLINE = "and long story short, Gary's getting a second interview."
ENTRY = SETUP + PUNCHLINE


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be one line of 1 to 200 characters")
    # Check the encoded size before creating or opening any output file.
    if len(ENTRY.encode("utf-8")) != 138:
        raise ValueError("Entry must be exactly 138 UTF-8 bytes")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "entry.txt").open("w", encoding="utf-8") as output:
        output.write(ENTRY)


if __name__ == "__main__":
    main()
