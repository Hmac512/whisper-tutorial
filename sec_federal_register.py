import requests
import csv
import time
import json

BASE_URL = "https://www.federalregister.gov/api/v1/documents.json"
PARAMS = {
    "conditions[agency_ids][]": "466",
    "order": "newest",
    "per_page": 1000,
    "fields[]": ["title", "publication_date", "document_number", "html_url", "pdf_url", "type", "abstract"],
    "conditions[publication_date][gte]": "2025-12-01",
    "conditions[publication_date][lte]": "2026-02-17",
}

OUTPUT_FILE = "sec_federal_register_dec2025_feb2026.csv"

all_results = []
page = 1

while True:
    print(f"Fetching page {page}...")
    params = {**PARAMS, "page": page}
    resp = requests.get(BASE_URL, params=params)
    data = resp.json()

    if page == 1:
        total = data.get("count", 0)
        total_pages = data.get("total_pages", 1)
        print(f"Total results: {total}, Total pages: {total_pages}")

    results = data.get("results", [])
    if not results:
        break

    all_results.extend(results)
    print(f"  Got {len(results)} results (total so far: {len(all_results)})")

    if page >= total_pages:
        break

    page += 1
    time.sleep(0.5)  # be nice to the API

# Write CSV
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["publication_date", "type", "document_number", "title", "abstract", "html_url", "pdf_url"])
    for r in all_results:
        writer.writerow([
            r.get("publication_date", ""),
            r.get("type", ""),
            r.get("document_number", ""),
            r.get("title", ""),
            r.get("abstract", ""),
            r.get("html_url", ""),
            r.get("pdf_url", ""),
        ])

print(f"\nDone! Wrote {len(all_results)} records to {OUTPUT_FILE}")
