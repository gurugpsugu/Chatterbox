import csv
import tempfile
import unittest
from pathlib import Path

from src.review_intelligence.pulse_data import (
    build_pulse,
    list_reviews,
    redact_review_text,
    validate_search_term,
)
from src.review_intelligence.prepare_public_snapshot import prepare_public_snapshot


class ReviewPulseDataTests(unittest.TestCase):
    def test_pulse_excludes_short_and_generic_praise_and_counts_actionable_themes(self):
        rows = [
            {
                "platform": "Google Play",
                "rating": "5",
                "review_date": "2026-11-25",
                "review_title": "",
                "review_text": "Good app",
            },
            {
                "platform": "Google Play",
                "rating": "1",
                "review_date": "2026-11-24",
                "review_title": "",
                "review_text": "Orders fail after stop loss trigger",
            },
            {
                "platform": "Apple App Store",
                "rating": "2",
                "review_date": "2026-11-23",
                "review_title": "",
                "review_text": "Brokerage charges are unclear to users",
            },
        ]

        result = build_pulse(rows)

        self.assertEqual(result["dataset_reviews"], 3)
        self.assertEqual(result["analyzed_reviews"], 2)
        self.assertEqual(result["excluded"], {"too_short": 0, "generic_praise": 1})
        self.assertEqual(result["top_themes"][0]["theme"], "Trading and orders")
        self.assertEqual(result["top_themes"][0]["negative_count"], 1)
        self.assertIn("Trading and orders", {item["theme"] for item in result["top_issues"]})

    def test_search_rejects_personal_identifiers_and_page_size_is_bounded(self):
        with self.assertRaisesRegex(ValueError, "personal or account identifiers"):
            validate_search_term("name@example.com")
        with self.assertRaisesRegex(ValueError, "Page size"):
            list_reviews([], page_size=51)

    def test_platform_segments_use_independent_denominators_and_shared_rules(self):
        rows = [
            {
                "platform": "Google Play",
                "rating": "1",
                "review_date": "2026-11-24",
                "review_title": "",
                "review_text": "Orders fail after stop loss trigger",
            },
            {
                "platform": "Google Play",
                "rating": "4",
                "review_date": "2026-11-23",
                "review_title": "",
                "review_text": "Simple interface for beginner investors",
            },
            {
                "platform": "Google Play",
                "rating": "5",
                "review_date": "2026-11-22",
                "review_title": "",
                "review_text": "Easy clean interface for new investors",
            },
            {
                "platform": "Apple App Store",
                "rating": "1",
                "review_date": "2026-11-24",
                "review_title": "",
                "review_text": "Customer support cannot solve account login problem",
            },
            {
                "platform": "Apple App Store",
                "rating": "5",
                "review_date": "2026-11-23",
                "review_title": "",
                "review_text": "Easy clean interface for new investors",
            },
        ]

        result = build_pulse(rows)
        android = result["platform_segments"]["Google Play"]
        ios = result["platform_segments"]["Apple App Store"]

        self.assertEqual(android["dataset_reviews"], 3)
        self.assertEqual(ios["dataset_reviews"], 2)
        self.assertEqual(android["low_star_share_pct"], 33.3)
        self.assertEqual(ios["low_star_share_pct"], 50.0)
        self.assertEqual(android["top_issues"][0]["theme"], "Trading and orders")
        self.assertEqual(ios["top_issues"][0]["theme"], "Account and support")
        self.assertEqual(android["label"], "Google Play · Android")
        self.assertEqual(ios["label"], "Apple App Store · iOS")

    def test_review_results_redact_identifiers_and_only_allow_known_store_links(self):
        rows = [{
            "platform": "Google Play",
            "rating": "1",
            "review_date": "2026-11-24",
            "review_title": "",
            "review_text": "Please call 9876543210 or email person@example.com",
            "source_url": "https://play.google.com/store/apps/details?id=com.example",
        }]

        result = list_reviews(rows)
        text = result["items"][0]["text"]

        self.assertNotIn("9876543210", text)
        self.assertNotIn("person@example.com", text)
        self.assertEqual(result["items"][0]["source_url"], rows[0]["source_url"])

    def test_untrusted_review_urls_are_not_returned_as_links(self):
        rows = [{
            "platform": "Google Play",
            "rating": "4",
            "review_date": "2026-11-24",
            "review_title": "",
            "review_text": "A useful review about easy account management",
            "source_url": "javascript:alert(1)",
        }]

        self.assertIsNone(list_reviews(rows)["items"][0]["source_url"])

    def test_public_snapshot_keeps_only_minimized_redacted_fields(self):
        source_fields = [
            "review_id",
            "platform",
            "rating",
            "review_date",
            "review_title",
            "review_text",
            "developer_reply",
            "source_url",
        ]
        with tempfile.TemporaryDirectory() as temp_dir:
            source_path = Path(temp_dir) / "raw.csv"
            output_path = Path(temp_dir) / "public.csv"
            with source_path.open("w", encoding="utf-8", newline="") as source_file:
                writer = csv.DictWriter(source_file, fieldnames=source_fields)
                writer.writeheader()
                writer.writerow({
                    "review_id": "private-review-id",
                    "platform": "Google Play",
                    "rating": "1",
                    "review_date": "2026-11-24",
                    "review_title": "Contact me",
                    "review_text": "My number is 9876543210 and email is test@example.com",
                    "developer_reply": "Private response",
                    "source_url": "https://play.google.com/store/apps/details?id=com.example",
                })

            self.assertEqual(prepare_public_snapshot(source_path, output_path), 1)

            with output_path.open(encoding="utf-8-sig", newline="") as snapshot_file:
                reader = csv.DictReader(snapshot_file)
                rows = list(reader)
                self.assertEqual(
                    reader.fieldnames,
                    ["platform", "rating", "review_date", "review_title", "review_text", "source_url"],
                )
            self.assertNotIn("9876543210", rows[0]["review_text"])
            self.assertNotIn("test@example.com", rows[0]["review_text"])
            self.assertNotIn("private-review-id", output_path.read_text(encoding="utf-8-sig"))
            self.assertNotIn("Private response", output_path.read_text(encoding="utf-8-sig"))


if __name__ == "__main__":
    unittest.main()
