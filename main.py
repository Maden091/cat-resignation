"""The Cat's One-Line Resignation Letter."""

RESIGNATION_LINE = (
    "I tender my formal resignation; "
    "the bottom of my bowl became visible, and you survived."
)


def validate_line(line: str) -> str:
    """Ensure the resignation line meets all competition constraints."""
    if "\n" in line or "\r" in line:
        raise ValueError("Resignation letter must be a single line.")
    if len(line) > 160:
        raise ValueError(f"Line exceeds 160 characters ({len(line)}).")
    words = line.split()
    if not (12 <= len(words) <= 16):
        raise ValueError(f"Word count must be 12-16, got {len(words)}.")
    if "http://" in line or "https://" in line:
        raise ValueError("Line must not contain URLs.")
    return line


def main() -> None:
    print(validate_line(RESIGNATION_LINE))


if __name__ == "__main__":
    main()
