"""Fetch NAV history for the six requested fund concepts from mfapi.in.

Run from the project root with:
    python live_nav_fetch.py

Important: the numeric codes printed in the assignment do not all match the
current mfapi.in metadata. This script uses the current, name-verified codes
listed below and records the assignment's code in `brief_code` for audit. Check
reports/live_api_code_mapping.md and confirm the correction with your instructor
if the rubric requires the original numbers exactly.

The combined CSV is saved to data/raw/live_nav.csv.
"""
from __future__ import annotations

from pathlib import Path
import sys
import time

import pandas as pd
import requests

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
OUTPUT_PATH = RAW_DIR / "live_nav.csv"
API_URL = "https://api.mfapi.in/mf/{scheme_code}"

# Current codes returned by mfapi.in search, then checked against each endpoint's
# meta.scheme_name on 2026-12-18. Plan choice follows the supplied fund_master
# where possible: HDFC is Direct; the five comparison schemes are Regular.
# `brief_code` preserves the numeric code written in the assignment for review.
SCHEMES = [
    {
        "code": 119018,
        "brief_code": 125497,
        "requested_name": "HDFC Top 100 Direct (current name: HDFC Large Cap Direct Growth)",
        "expected_name_parts": ["HDFC Large Cap", "Direct", "Growth"],
    },
    {
        "code": 103504,
        "brief_code": 119551,
        "requested_name": "SBI Bluechip (current name: SBI Large Cap Regular Growth)",
        "expected_name_parts": ["SBI Large Cap", "Regular", "Growth"],
    },
    {
        "code": 108466,
        "brief_code": 120503,
        "requested_name": "ICICI Bluechip (current name: ICICI Prudential Large Cap Regular Growth)",
        "expected_name_parts": ["ICICI Prudential Large Cap", "Regular", "Growth"],
    },
    {
        "code": 106235,
        "brief_code": 118632,
        "requested_name": "Nippon Large Cap Regular Growth",
        "expected_name_parts": ["Nippon India Large Cap", "Regular", "Growth"],
    },
    {
        "code": 112277,
        "brief_code": 119092,
        "requested_name": "Axis Bluechip (current name: Axis Large Cap Regular Growth)",
        "expected_name_parts": ["Axis Large Cap", "Regular", "Growth"],
    },
    {
        "code": 114458,
        "brief_code": 120841,
        "requested_name": "Kotak Bluechip (current name: Kotak Large Cap Regular Growth)",
        "expected_name_parts": ["Kotak Large Cap", "Regular", "Growth"],
    },
]


def fetch_scheme(scheme: dict[str, object]) -> list[dict[str, object]]:
    scheme_code = int(scheme["code"])
    url = API_URL.format(scheme_code=scheme_code)
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    payload = response.json()
    if not isinstance(payload, dict):
        raise ValueError(f"Unexpected API response for {scheme_code}: expected a JSON object")

    meta = payload.get("meta") or {}
    observations = payload.get("data")
    if not isinstance(observations, list) or not observations:
        raise ValueError(f"No NAV observations returned for {scheme_code}")

    meta_code = meta.get("scheme_code")
    if meta_code is not None and str(meta_code) != str(scheme_code):
        raise ValueError(f"Requested {scheme_code}, but API metadata returned code {meta_code}")

    actual_name = str(meta.get("scheme_name") or "")
    expected_parts = scheme["expected_name_parts"]
    missing_parts = [part for part in expected_parts if part.lower() not in actual_name.lower()]
    if missing_parts:
        raise ValueError(
            f"Code {scheme_code} did not resolve to the expected scheme. "
            f"API name={actual_name!r}; missing name fragments={missing_parts}"
        )

    rows: list[dict[str, object]] = []
    for item in observations:
        if not isinstance(item, dict) or "date" not in item or "nav" not in item:
            continue
        nav_value = pd.to_numeric(item["nav"], errors="coerce")
        if pd.isna(nav_value):
            continue
        rows.append(
            {
                "scheme_code": scheme_code,
                "brief_code": int(scheme["brief_code"]),
                "requested_name": str(scheme["requested_name"]),
                "scheme_name": actual_name,
                # Keep the API's DD-MM-YYYY text for an auditable raw extract.
                "date": str(item["date"]),
                "nav": float(nav_value),
                "source_url": url,
            }
        )

    if not rows:
        raise ValueError(f"No usable date/NAV rows returned for {scheme_code}")
    return rows


def main() -> int:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    all_rows: list[dict[str, object]] = []
    failures: list[str] = []

    print("Using current name-verified MFAPI codes. Original brief codes are retained in `brief_code`.")
    for index, scheme in enumerate(SCHEMES):
        print(f"Fetching {scheme['requested_name']} (API code {scheme['code']}) ...")
        try:
            rows = fetch_scheme(scheme)
            all_rows.extend(rows)
            print(f"  OK — {len(rows):,} NAV rows; API name: {rows[0]['scheme_name']}")
        except (requests.RequestException, ValueError, TypeError) as exc:
            failures.append(f"{scheme['code']} ({scheme['requested_name']}): {exc}")
            print(f"  FAILED — {exc}")
        if index < len(SCHEMES) - 1:
            time.sleep(0.25)

    if failures:
        print("\nOne or more schemes failed name/code validation. No CSV was written.", file=sys.stderr)
        for failure in failures:
            print(f"- {failure}", file=sys.stderr)
        return 1

    frame = pd.DataFrame(all_rows)
    frame.to_csv(OUTPUT_PATH, index=False, encoding="utf-8")
    print(f"\nSaved {len(frame):,} rows for {len(SCHEMES)} schemes to:")
    print(OUTPUT_PATH.relative_to(BASE_DIR))
    print("\nLatest API-returned row for each scheme:")
    print(
        frame.drop_duplicates("scheme_code", keep="first")[
            ["brief_code", "scheme_code", "scheme_name", "date", "nav"]
        ].to_string(index=False)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
