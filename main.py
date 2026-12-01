"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes a single-line excuse for skipping a meeting to
/output/entry.txt. The sealed gate requires UTF-8 text of 1 to 140
characters, not only whitespace, so the entry is validated before it
is written and read back afterwards.
"""

import os

ENTRY = (
    "Can't make it — the Wi-Fi died, the backup Wi-Fi died, "
    "and my phone autocorrected 'joining now' to 'joining never.'"
)

MAX_CHARS = 140


def validate_entry(line: str) -> str:
    """Return the line if it is a valid one-line entry, else raise."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no leading/trailing whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry must not contain control characters")
    return line


def write_entry(line: str, path: str = "/output/entry.txt") -> int:
    """Validate the line and write it (with a trailing newline) to path."""
    valid = validate_entry(line)
    out_dir = os.path.dirname(path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(valid + "\n")
    # Read back and verify the file holds exactly what we validated.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != valid + "\n":
        raise RuntimeError("read-back mismatch: entry.txt does not hold the entry")
    return len(valid)


def main() -> None:
    chars = write_entry(ENTRY)
    print(f"Wrote {chars} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
