"""Writes one elevator's petty excuse for pausing between floors."""

from pathlib import Path

LINE = (
    "I stopped between 7 and 8 because he pressed every button, "
    "then mashed Close Door like I was the one wasting his time."
)


def check_shaft_clearance(text: str) -> None:
    """Refuse to travel if the excuse will not fit through the doors."""
    if "\n" in text or "\r" in text:
        raise ValueError("This lift excuse is straddling two landings; one line only.")
    if len(text) > 160:
        raise ValueError(
            f"This lift excuse is {len(text)} characters; the shaft allows 160."
        )


def main() -> None:
    check_shaft_clearance(LINE)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
