#!/usr/bin/env bash
# The prefilled run: Austin, Texas and Times Square, New York, check-in 30 days ahead (needs APIFY_TOKEN).
set -euo pipefail
: "${APIFY_TOKEN:?set APIFY_TOKEN}"
curl -s -X POST "https://api.apify.com/v2/acts/vncntlabs~google-hotels-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"destinations":["Austin, Texas","Times Square, New York, NY"],"checkInDates":["+30"]}' \
  | python3 -c '
import json, sys
rows = json.load(sys.stdin)
for s in (r for r in rows if r.get("type") == "search"):
    print(s["destination"], "| check-in", s["checkIn"], "|", s["hotelsDelivered"], "hotels | median $", s["medianPrice"])
for h in [r for r in rows if r.get("type") == "hotel"][:10]:
    print(h["destination"], "|", h["name"], "|", h.get("pricePerNight"))'
