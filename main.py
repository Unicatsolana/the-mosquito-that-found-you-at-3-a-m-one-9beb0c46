"""Write the mosquito's one smug line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "3:04 a.m. under your bedroom blanket, I bit your left shin. "
    "You blamed the cat. I let you."
)


def main() -> None:
    assert len(LINE) <= 100, len(LINE)
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
