import os
from pathlib import Path

ENTRY = (
    "Please accept my resignation; management repeatedly closed the bathroom door "
    "and ignored my 3 AM performance reviews."
)


def validate_entry(text: str) -> str:
    """Validate that the entry is a clean, single-line string within 1-160 chars."""
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if not (1 <= len(text) <= 160):
        raise ValueError("Entry must be between 1 and 160 characters.")
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered:
        raise ValueError("Entry must not contain URLs.")
    return text


def main() -> None:
    """Print the resignation line and optionally write it to the output directory."""
    entry = validate_entry(ENTRY)
    print(entry)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = Path(output_dir)
    if output_path.is_dir():
        try:
            (output_path / "entry.txt").write_text(f"{entry}\n", encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()
