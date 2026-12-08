"""Write one Solana lowest-price prediction line for the next 24 hours."""

from pathlib import Path

ENTRY = (
    "$56.87 is SOL's next-24h low: the $62.23-to-$58.68 slide broke $60 "
    "support on a 17% weekly drop, inviting one stop-run before bids return."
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
