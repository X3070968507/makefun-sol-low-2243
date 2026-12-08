"""Write one Solana lowest-price prediction line for the next 24 hours."""

from pathlib import Path

ENTRY = (
    "$57.42 is SOL's next-24h low: $60 keeps rejecting price after a "
    "17% weekly slide, so sellers sweep the $58.68 low before buyers defend."
)


def main() -> None:
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
