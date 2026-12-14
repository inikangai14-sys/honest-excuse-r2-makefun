import os
from pathlib import Path

LINE = (
    "Sorry, boss, it's late because I opened report_final_v7.xlsx every "
    "morning, felt briefly employed, and closed it without changing a cell."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
