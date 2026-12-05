#!/usr/bin/env bash
# Browse the register: London sponsors on the Skilled Worker route with a B rating (needs APIFY_TOKEN).
set -euo pipefail
: "${APIFY_TOKEN:?set APIFY_TOKEN}"
curl -s -X POST "https://api.apify.com/v2/acts/vncntlabs~uk-visa-sponsors/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode":"browse","towns":["London"],"routes":["Skilled Worker"],"ratings":["B"],"maxResults":20}' \
  | python3 -c 'import json,sys; [print(s["organisationName"], "|", s["town"], "|", ", ".join(s["routes"]), "|", ", ".join(s["ratings"])) for s in json.load(sys.stdin)]'
