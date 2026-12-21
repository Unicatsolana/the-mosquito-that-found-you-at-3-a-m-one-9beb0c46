"""Entry Make.fun: satu baris dari nyamuk yang menemukan target jam 3 a.m."""

from pathlib import Path

LINE = (
    "Your fan died at 3:14 a.m., so from the curtain "
    "I bit your left ankle. Thanks for that."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
