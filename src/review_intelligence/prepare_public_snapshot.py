"""Create a minimized, redacted review CSV suitable for public hosting."""

from __future__ import annotations

import csv
from pathlib import Path

from src.review_intelligence.pulse_data import (
    DEFAULT_REVIEWS_PATH,
    _safe_source_url,
    redact_review_text,
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_PATH = PROJECT_ROOT / "data" / "review_snapshot.csv"
OUTPUT_FIELDS = ("platform", "rating", "review_date", "review_title", "review_text", "source_url")


def prepare_public_snapshot(
    source_path: Path = DEFAULT_REVIEWS_PATH.parent / "groww_reviews.csv",
    output_path: Path = OUTPUT_PATH,
) -> int:
    with source_path.open(encoding="utf-8-sig", newline="") as source_file:
        reader = csv.DictReader(source_file)
        required = set(OUTPUT_FIELDS)
        missing = required.difference(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Source CSV is missing required columns: {', '.join(sorted(missing))}")
        rows = list(reader)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8-sig", newline="") as snapshot_file:
        writer = csv.DictWriter(snapshot_file, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow({
                "platform": (row.get("platform") or "").strip(),
                "rating": (row.get("rating") or "").strip(),
                "review_date": (row.get("review_date") or "").strip(),
                "review_title": redact_review_text((row.get("review_title") or "").strip()),
                "review_text": redact_review_text((row.get("review_text") or "").strip()),
                "source_url": _safe_source_url((row.get("source_url") or "").strip()) or "",
            })
    return len(rows)


def main() -> int:
    count = prepare_public_snapshot()
    print(f"Prepared {count} minimized review records at {OUTPUT_PATH.relative_to(PROJECT_ROOT)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
