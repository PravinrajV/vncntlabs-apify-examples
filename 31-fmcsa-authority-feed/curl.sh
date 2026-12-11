#!/usr/bin/env bash
# The prefilled run: every lapse, reinstatement and new authority from the last 3 days, all states (needs APIFY_TOKEN).
# A new feed name returns everything in the window once; running the same name again returns only what is new.
set -euo pipefail
: "${APIFY_TOKEN:?set APIFY_TOKEN}"
curl -s -X POST "https://api.apify.com/v2/acts/vncntlabs~fmcsa-authority-feed/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"feedName":"example-curl-prefill","lookbackDays":3}' \
  | python3 -c '
import json, sys, collections
rows = json.load(sys.stdin)
print(dict(collections.Counter(r["eventType"] for r in rows)))
for r in rows[:10]:
    print(r["eventType"], "|", r["eventDate"], "|", r["legalName"], "|", r["businessState"], "|", r.get("lastInsurer"))'
