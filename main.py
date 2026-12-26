"""One text message from an empty coffee cup at 3 PM."""
from pathlib import Path

LINE = (
    "3:00 PM. Still empty. I've started telling the water cooler "
    "we're on a break - refill me before I make it official."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
