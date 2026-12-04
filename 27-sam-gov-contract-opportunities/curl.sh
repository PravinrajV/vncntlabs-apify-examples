#!/usr/bin/env bash
# Run vncntlabs/sam-gov-contract-opportunities with the prefilled input (needs APIFY_TOKEN).
set -euo pipefail
: "${APIFY_TOKEN:?set APIFY_TOKEN}"
curl -s -X POST "https://api.apify.com/v2/acts/vncntlabs~sam-gov-contract-opportunities/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"naicsCodes":["5415"],"postedWithinDays":14,"maxResults":10}' \
  | python3 -c 'import json,sys; [print(n["daysLeft"], n["naicsCode"], n["title"][:70], n["samUrl"]) for n in json.load(sys.stdin)]'
