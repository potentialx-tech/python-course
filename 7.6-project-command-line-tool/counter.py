"""Counts the words in a text file."""

import argparse
from pathlib import Path


def read_words(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8").lower()
    words = []
    for word in text.split():
        clean = word.strip(".,;:!?")
        if clean:
            words.append(clean)
    return words


def count(words: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def ranking(counts: dict[str, int], n: int) -> list[tuple[str, int]]:
    ordered = sorted(counts.items(), key=lambda p: p[1], reverse=True)
    return ordered[:n]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="the text file you want to count")
    parser.add_argument(
        "--top",
        type=int,
        default=5,
        metavar="N",
        help="how many words to show (5 if you don't say)",
    )
    parser.add_argument(
        "--min",
        type=int,
        default=1,
        metavar="N",
        help="skip words shorter than N letters",
    )
    args = parser.parse_args()

    path = Path(args.file)
    if not path.exists():
        parser.error(f"can't find the file {path}")
    words = [w for w in read_words(path) if len(w) >= args.min]
    counts = count(words)
    print(f"{len(words)} words, {len(counts)} different")
    for word, times in ranking(counts, args.top):
        print(f"{times:>3}  {word}")


if __name__ == "__main__":
    main()
