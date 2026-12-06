#!/usr/bin/env bash
# The prefilled run: 50 dentists in Austin, TX with phone, website, rating and a Google Maps link (needs APIFY_TOKEN).
set -euo pipefail
: "${APIFY_TOKEN:?set APIFY_TOKEN}"
curl -s -X POST "https://api.apify.com/v2/acts/vncntlabs~local-business-leads/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"categories":["dentist"],"locations":["Austin, TX"],"maxLeadsPerLocation":50}' \
  | python3 -c 'import json,sys; [print(b["name"], "|", b.get("phone"), "|", b.get("website"), "|", b.get("rating"), "|", b.get("reviews")) for b in json.load(sys.stdin) if b.get("type") != "location"]'
