from pathlib import Path

LINE = (
    "Mayo the outsides of two thick sourdough slices, fill with 50g grated "
    "sharp cheddar and 30g Gruyère to the edges, fry in a dry pan on low "
    "4 minutes a side so edge cheese crisps into a frico skirt."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
