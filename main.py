from pathlib import Path

LINE = (
    "At 7:00 my alarm rang inside a dream, so I snoozed it, "
    "emailed Dream HR, and slept through the real one."
)


def main() -> None:
    output_dir = Path("/output") if Path("/output").exists() else Path("out")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
