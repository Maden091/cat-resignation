import os

LINE = (
    "I tender my formal resignation; the bottom of my bowl became visible, "
    "and you survived."
)


def validate_one_line(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("Resignation line must not be empty.")
    if "\n" in text or "\r" in text or len(text.splitlines()) != 1:
        raise ValueError("Resignation line must be a single line.")
    return text


def resolve_output_dir() -> str:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return raw if raw else "/output"


def main() -> None:
    line = validate_one_line(LINE)
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
