"""Local, inspectable review analysis for the Weekly Pulse prototype."""

from __future__ import annotations

import csv
import re
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_REVIEWS_PATH = PROJECT_ROOT / "data" / "review_snapshot.csv"

MIN_REVIEW_WORDS = 4
GENERIC_PRAISE = {
    "good",
    "good app",
    "great",
    "great app",
    "nice",
    "nice app",
    "very good",
    "very good app",
    "excellent",
    "excellent app",
    "best app",
    "awesome",
    "super",
    "thank you",
    "thanks",
}

THEME_RULES: tuple[tuple[str, tuple[str, ...]], ...] = (
    (
        "App reliability",
        ("not working", "crash", "freeze", "lag", "slow", "loading", "error", "bug", "glitch", "hang", "server"),
    ),
    (
        "Fees and charges",
        ("brokerage", "charge", "charges", "fee", "fees", "dp charge", "stt", "gst", "deduct", "hidden"),
    ),
    (
        "Account and support",
        ("customer care", "customer support", "support", "refund", "withdraw", "deposit", "bank", "kyc", "account", "verification", "ticket"),
    ),
    (
        "Trading and orders",
        ("order", "trading", "trade", "f&o", "option", "stop loss", "stoploss", "execution", "intraday"),
    ),
    (
        "Mutual funds",
        ("mutual fund", "sip", "nav", "redemption", "redeem", "portfolio", "elss", "scheme", "fund"),
    ),
    (
        "Feature requests",
        ("feature", "please add", "suggestion", "suggest", "would like", "request", "add option"),
    ),
    (
        "Ease of use",
        ("easy", "simple", "user interface", "interface", "beginner", "clean", "clear", "navigation", "intuitive"),
    ),
)

FEE_MENTION_RULES: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("Brokerage", ("brokerage",)),
    ("DP charges", ("dp charge", "dp charges")),
    ("Taxes and statutory charges", ("stt", "stamp duty", "gst", "sebi charge")),
    ("Expense ratio", ("expense ratio",)),
    ("Exit load", ("exit load",)),
    ("Other fees or charges", ("fee", "fees", "charge", "charges", "deduct")),
)
PLATFORM_LABELS = {
    "Google Play": "Google Play · Android",
    "Apple App Store": "Apple App Store · iOS",
}

_WORD_RE = re.compile(r"\b[\w'-]+\b", re.UNICODE)
_EMAIL_RE = re.compile(r"(?<![\w.+-])[\w.+-]+@[\w-]+(?:\.[\w-]+)+(?![\w.-])", re.IGNORECASE)
_PAN_RE = re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b", re.IGNORECASE)
_AADHAAR_RE = re.compile(r"(?<!\d)(?:\d[ -]?){11}\d(?!\d)")
_PHONE_RE = re.compile(r"(?<!\d)(?:\+?91[\s-]?)?[6-9]\d{9}(?!\d)")
_LONG_NUMBER_RE = re.compile(r"(?<!\d)\d{9,18}(?!\d)")
_URL_RE = re.compile(r"\bhttps?://\S+", re.IGNORECASE)
_SENSITIVE_SEARCH_RE = re.compile(
    r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+|\b[A-Z]{5}\d{4}[A-Z]\b|"
    r"(?<!\d)(?:\d[ -]?){11}\d(?!\d)|(?<!\d)(?:\+?91[\s-]?)?[6-9]\d{9}(?!\d)|"
    r"(?<!\d)\d{9,18}(?!\d)",
    re.IGNORECASE,
)


def load_reviews(path: Path = DEFAULT_REVIEWS_PATH) -> list[dict[str, str]]:
    """Load the checked-in review snapshot; do not make network or model calls."""
    with path.open(encoding="utf-8-sig", newline="") as review_file:
        reader = csv.DictReader(review_file)
        required = {"platform", "rating", "review_date", "review_title", "review_text"}
        missing = required.difference(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Review CSV is missing required columns: {', '.join(sorted(missing))}")
        return [
            {key: str(value or "").strip() for key, value in row.items()}
            for row in reader
        ]


def _rating(row: dict[str, str]) -> int | None:
    try:
        rating = int(float(row.get("rating", "")))
    except (TypeError, ValueError):
        return None
    return rating if 1 <= rating <= 5 else None


def _review_text(row: dict[str, str]) -> str:
    return " ".join(
        value for value in (row.get("review_title", "").strip(), row.get("review_text", "").strip())
        if value
    )


def classify_review(text: str) -> str:
    normalized = re.sub(r"\s+", " ", text.casefold())
    for theme, terms in THEME_RULES:
        if any(term in normalized for term in terms):
            return theme
    return "Other / unclear"


def _is_generic_praise(text: str, rating: int | None) -> bool:
    normalized = re.sub(r"[^\w\s]", "", text.casefold())
    normalized = re.sub(r"\s+", " ", normalized).strip()
    return rating is not None and rating >= 4 and normalized in GENERIC_PRAISE


def _word_count(text: str) -> int:
    return len(_WORD_RE.findall(text))


def _review_date(row: dict[str, str]) -> str:
    value = row.get("review_date", "").strip()
    if not value:
        return ""
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).date().isoformat()
    except ValueError:
        return value[:10]


def _fee_mentions(text: str) -> list[str]:
    normalized = text.casefold()
    mentions = [
        label for label, terms in FEE_MENTION_RULES
        if any(term in normalized for term in terms)
    ]
    return mentions


def _build_segment(rows: list[dict[str, str]]) -> dict[str, Any]:
    ratings = [_rating(row) for row in rows]
    valid_ratings = [rating for rating in ratings if rating is not None]
    dates = sorted(date for date in (_review_date(row) for row in rows) if date)

    excluded_short = 0
    excluded_praise = 0
    themes: Counter[str] = Counter()
    negative_by_theme: Counter[str] = Counter()
    fee_mentions: Counter[str] = Counter()

    for row in rows:
        text = _review_text(row)
        rating = _rating(row)
        if _is_generic_praise(text, rating):
            excluded_praise += 1
            continue
        if _word_count(text) < MIN_REVIEW_WORDS:
            excluded_short += 1
            continue

        theme = classify_review(text)
        themes[theme] += 1
        if rating is not None and rating <= 2:
            negative_by_theme[theme] += 1
        fee_mentions.update(_fee_mentions(text))

    analyzed = sum(themes.values())
    theme_rows = [
        {
            "theme": theme,
            "review_count": count,
            "share_pct": round(count / analyzed * 100, 1) if analyzed else 0,
            "negative_count": negative_by_theme[theme],
            "negative_share_pct": round(negative_by_theme[theme] / count * 100, 1) if count else 0,
        }
        for theme, count in themes.most_common()
    ]
    top_themes = [item for item in theme_rows if item["theme"] != "Other / unclear"][:3]
    top_issues = sorted(
        (
            item for item in theme_rows
            if item["negative_count"] > 0 and item["theme"] != "Other / unclear"
        ),
        key=lambda item: (-item["negative_count"], item["theme"]),
    )[:3]
    rating_counts = {
        str(star): sum(rating == star for rating in valid_ratings)
        for star in range(1, 6)
    }
    low_star_count = rating_counts["1"] + rating_counts["2"]

    return {
        "dataset_reviews": len(rows),
        "analyzed_reviews": analyzed,
        "low_star_count": low_star_count,
        "low_star_share_pct": round(low_star_count / len(valid_ratings) * 100, 1) if valid_ratings else 0,
        "excluded": {
            "too_short": excluded_short,
            "generic_praise": excluded_praise,
        },
        "date_range": {
            "from": dates[0] if dates else None,
            "to": dates[-1] if dates else None,
        },
        "average_rating": round(sum(valid_ratings) / len(valid_ratings), 2) if valid_ratings else None,
        "rating_counts": rating_counts,
        "themes": theme_rows,
        "top_themes": top_themes,
        "top_issues": top_issues,
        "fee_mentions": [
            {"label": label, "count": count}
            for label, count in fee_mentions.most_common()
        ],
    }


def build_pulse(rows: list[dict[str, str]]) -> dict[str, Any]:
    """Build overall and per-platform aggregates with identical inclusion rules."""
    platform_rows: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        platform = row.get("platform") or "Unknown"
        platform_rows.setdefault(platform, []).append(row)

    overview = _build_segment(rows)
    overview["platform_counts"] = {
        platform: len(items)
        for platform, items in platform_rows.items()
    }
    overview["platform_segments"] = {
        platform: {
            "label": PLATFORM_LABELS.get(platform, platform),
            **_build_segment(items),
        }
        for platform, items in platform_rows.items()
    }
    overview["methodology"] = (
        "A transparent keyword-based first pass. Reviews under four words and exact generic praise "
        "are excluded from theme counts using the same rules for each platform. Low ratings are a "
        "triage signal, not proof of cause or representative sentiment. No LLM is used."
    )
    return overview


def redact_review_text(text: str) -> str:
    """Redact common contact and financial identifiers before review text is returned."""
    redacted = _URL_RE.sub("[link removed]", text)
    redacted = _EMAIL_RE.sub("[redacted]", redacted)
    redacted = _PAN_RE.sub("[redacted]", redacted)
    redacted = _AADHAAR_RE.sub("[redacted]", redacted)
    redacted = _PHONE_RE.sub("[redacted]", redacted)
    redacted = _LONG_NUMBER_RE.sub("[redacted]", redacted)
    return re.sub(r"\s+", " ", redacted).strip()


def validate_search_term(query: str) -> str:
    term = query.strip()
    if len(term) > 80:
        raise ValueError("Search terms must be 80 characters or fewer.")
    if _SENSITIVE_SEARCH_RE.search(term):
        raise ValueError("Do not search for personal or account identifiers.")
    return term


def _safe_source_url(value: str) -> str | None:
    parsed = urlparse(value)
    if parsed.scheme != "https" or parsed.hostname not in {"play.google.com", "apps.apple.com"}:
        return None
    return value


def list_reviews(
    rows: list[dict[str, str]],
    *,
    source: str = "",
    rating: int | None = None,
    query: str = "",
    page: int = 1,
    page_size: int = 20,
) -> dict[str, Any]:
    if page < 1:
        raise ValueError("Page must be at least 1.")
    if page_size < 1 or page_size > 50:
        raise ValueError("Page size must be between 1 and 50.")
    safe_query = validate_search_term(query).casefold()

    matches = []
    for row in rows:
        if source and row.get("platform") != source:
            continue
        if rating is not None and _rating(row) != rating:
            continue
        text = _review_text(row)
        if safe_query and safe_query not in text.casefold():
            continue
        matches.append((row, text))

    matches.sort(key=lambda item: _review_date(item[0]), reverse=True)
    total = len(matches)
    start = (page - 1) * page_size
    items = []
    for row, text in matches[start:start + page_size]:
        items.append({
            "platform": row.get("platform") or "Unknown",
            "rating": _rating(row),
            "date": _review_date(row),
            "text": redact_review_text(text),
            "theme": classify_review(text),
            "fee_mentions": _fee_mentions(text),
            "source_url": _safe_source_url(row.get("source_url", "")),
        })
    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size,
        "pages": (total + page_size - 1) // page_size,
    }
