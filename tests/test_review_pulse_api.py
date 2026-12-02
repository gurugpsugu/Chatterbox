import unittest
from unittest.mock import patch

import app as web_app


class ReviewPulseApiTests(unittest.TestCase):
    def test_pulse_endpoint_exposes_balanced_platform_segments(self):
        result = web_app.pulse()

        self.assertEqual(sum(result["platform_counts"].values()), result["dataset_reviews"])
        self.assertEqual(
            result["platform_segments"]["Google Play"]["label"],
            "Google Play · Android",
        )
        self.assertEqual(
            result["platform_segments"]["Apple App Store"]["label"],
            "Apple App Store · iOS",
        )
        self.assertEqual(
            sum(segment["analyzed_reviews"] for segment in result["platform_segments"].values()),
            result["analyzed_reviews"],
        )

    def test_pulse_endpoint_returns_aggregates_from_the_local_snapshot(self):
        rows = [{
            "platform": "Google Play",
            "rating": "1",
            "review_date": "2026-11-24",
            "review_title": "",
            "review_text": "Orders fail after stop loss trigger",
        }]
        with patch.object(web_app, "load_reviews", return_value=rows):
            result = web_app.pulse()

        self.assertEqual(result["dataset_reviews"], 1)
        self.assertEqual(result["top_issues"][0]["theme"], "Trading and orders")

    def test_review_endpoint_filters_by_source_and_rating(self):
        rows = [
            {
                "platform": "Google Play",
                "rating": "1",
                "review_date": "2026-11-24",
                "review_title": "",
                "review_text": "Orders fail after stop loss trigger",
            },
            {
                "platform": "Apple App Store",
                "rating": "5",
                "review_date": "2026-11-23",
                "review_title": "",
                "review_text": "A useful review about easy account management",
            },
        ]
        with patch.object(web_app, "load_reviews", return_value=rows):
            result = web_app.review_list(
                web_app.ReviewSearchRequest(source="Google Play", rating=1),
            )

        self.assertEqual(result["total"], 1)
        self.assertEqual(result["items"][0]["platform"], "Google Play")

    def test_review_endpoint_rejects_personal_search_and_invalid_source(self):
        with self.assertRaises(web_app.HTTPException) as personal_search:
            web_app.review_list(web_app.ReviewSearchRequest(query="person@example.com"))
        self.assertEqual(personal_search.exception.status_code, 400)

        with self.assertRaises(web_app.HTTPException) as invalid_source:
            web_app.review_list(web_app.ReviewSearchRequest(source="Unknown Store"))
        self.assertEqual(invalid_source.exception.status_code, 400)


if __name__ == "__main__":
    unittest.main()
