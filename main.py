"""It Works on My Machine: One Line Excuse.

Writes the single excuse line to /output/entry.txt (UTF-8, one line,
no trailing newline), falling back to a relative output/ directory
when /output cannot be used.
"""

from pathlib import Path

LINE = (
    "It works on my machine because I shipped my .env with "
    "ALLOW_EVERYONE_ADMIN=true; at 8:02 a.m. 4,812 customers found "
    "the admin panel, and one politely set every price to $1."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Enforce the sealed gate before anything is written.

    The gate accepts UTF-8 text of 1 to 200 characters that is not
    only white space. This entry is stricter: exactly one line, no
    leading or trailing white space, so the bytes on disk are the
    line itself with no trailing newline.
    """
    if not line or not line.strip():
        raise ValueError("entry line must not be empty")
    if line != line.strip():
        raise ValueError("entry line must not have surrounding white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters; gate allows {MAX_CHARS}"
        )
    # The line must round-trip as UTF-8 exactly as written.
    assert line.encode("utf-8").decode("utf-8") == line
    return line


def output_path() -> Path:
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.write_bytes(b"")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    line = validate(LINE)
    output_path().write_bytes(line.encode("utf-8"))


if __name__ == "__main__":
    main()
