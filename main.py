"""One word, chosen well.

Writes exactly one word to /output/entry.txt.
No dependencies, no network, fully deterministic.
"""

from pathlib import Path

WORD = "widdershins"


def _validate(word: str) -> str:
    """Return the word unchanged, or fail loudly if it is not one word."""
    if not word or word.strip() != word or len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    return word


def main() -> None:
    word = _validate(WORD)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    # No trailing newline: the file is the word and nothing else.
    output_path.write_text(word, encoding="utf-8")


if __name__ == "__main__":
    main()
