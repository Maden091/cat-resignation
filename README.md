# The Cat's One-Line Resignation

A minimal Python script that outputs a cat's formal one-line resignation letter.

## Behavior

- Validates that the resignation text is strictly a single line.
- Writes the exact line followed by a newline (`\n`) to `entry.txt` inside the directory specified by `MAKEFUN_OUTPUT_DIR` (or `/output` when the environment variable is unset).
- Creates the output directory if it does not already exist.
- Prints the same line to stdout.

## Run

```bash
python3 main.py
```

Or specify a custom output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/cat-resignation-out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
