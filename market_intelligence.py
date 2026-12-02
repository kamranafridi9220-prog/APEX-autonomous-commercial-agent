
# APEX AI - Live UK Market Intelligence

import requests
import json

from datetime import datetime, timedelta, timezone
from urllib.parse import urljoin, urlparse


API_URL = (
    "https://www.find-tender.service.gov.uk"
    "/api/1.0/ocdsReleasePackages"
)

KEYWORDS = [
    "security services",
    "security guarding",
    "manned guarding",
    "security officers",
    "cctv",
    "access control",
    "alarm response",
    "key holding",
    "facilities management",
    "fire alarm",
    "mobile patrol"
]


def fetch_tenders(days=30, max_pages=20):

    now = datetime.now(timezone.utc)
    start = now - timedelta(days=days)

    params = {
        "updatedFrom": start.strftime("%Y-%m-%dT%H:%M:%S"),
        "updatedTo": now.strftime("%Y-%m-%dT%H:%M:%S"),
        "limit": 100
    }

    url = API_URL
    releases = []

    for page in range(max_pages):

        print(f"Downloading procurement page {page + 1}...")

        response = requests.get(
            url,
            params=params,
            timeout=45
        )

        response.raise_for_status()

        data = response.json()

        releases.extend(data.get("releases", []))

        next_url = data.get("links", {}).get("next")

        if not next_url:
            break

        url = urljoin(API_URL, next_url)

        if urlparse(url).netloc != urlparse(API_URL).netloc:
            raise ValueError("Unexpected pagination host")

        params = None

    return releases


def extract_opportunities(releases):

    opportunities = []
    latest_releases = {}
    now = datetime.now(timezone.utc)

    # Retain latest available release per procurement

    for release in releases:

        key = release.get("ocid") or release.get("id")

        if not key:
            continue

        existing = latest_releases.get(key)

        if not existing or (
            release.get("date", "")
            >= existing.get("date", "")
        ):
            latest_releases[key] = release

    for release in latest_releases.values():

        tender = release.get("tender") or {}

        title = tender.get("title") or ""
        description = tender.get("description") or ""

        text = f"{title} {description}".lower()

        matched_keywords = [
            keyword for keyword in KEYWORDS
            if keyword in text
        ]

        if not matched_keywords:
            continue

        if tender.get("status") != "active":
            continue

        deadline = (
            tender.get("tenderPeriod") or {}
        ).get("endDate")

        if not deadline:
            continue

        try:

            deadline_date = datetime.fromisoformat(
                deadline.replace("Z", "+00:00")
            )

            if deadline_date.tzinfo is None:
                continue

            if deadline_date <= now:
                continue

        except (ValueError, TypeError):
            continue

        value = tender.get("value") or {}
        amount = value.get("amount")
        currency = value.get("currency")

        buyer = (
            release.get("buyer") or {}
        ).get("name", "Not published")

        relevance_score = min(
            len(matched_keywords) * 20,
            100
        )

        notice_id = release.get("id", "")

        opportunity = {
            "notice_id": notice_id,
            "ocid": release.get("ocid"),
            "title": title,
            "buyer": buyer,
            "contract_value": amount,
            "currency": currency,
            "deadline": deadline,
            "description": description,
            "matched_keywords": matched_keywords,
            "relevance_score": relevance_score,
            "source": "Find a Tender",
            "source_url": (
                "https://www.find-tender.service.gov.uk"
                f"/Notice/{notice_id}"
            )
        }

        opportunities.append(opportunity)

    return sorted(
        opportunities,
        key=lambda item: (
            -item["relevance_score"],
            item["deadline"]
        )
    )


def discover_opportunities(days=30, max_pages=20):

    releases = fetch_tenders(days, max_pages)

    opportunities = extract_opportunities(releases)

    print(f"\nProcurement releases scanned: {len(releases)}")
    print(f"Relevant opportunities: {len(opportunities)}")

    return opportunities


if __name__ == "__main__":

    print("=" * 60)
    print("APEX AI - LIVE MARKET INTELLIGENCE")
    print("=" * 60)

    opportunities = discover_opportunities()

    for index, opportunity in enumerate(
        opportunities[:15], start=1
    ):

        print(f"\nOPPORTUNITY {index}")
        print("-" * 60)

        print(f"Title: {opportunity['title']}")
        print(f"Buyer: {opportunity['buyer']}")
        print(f"Value: {opportunity['contract_value']}")
        print(f"Currency: {opportunity['currency']}")
        print(f"Deadline: {opportunity['deadline']}")
        print(f"Relevance: {opportunity['relevance_score']}/100")
        print(f"Source: {opportunity['source_url']}")

    with open(
        "live_opportunities.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            opportunities,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nMarket intelligence extraction complete.")

    print(
        "Contains public sector information licensed "
        "under the Open Government Licence v3.0."
    )
