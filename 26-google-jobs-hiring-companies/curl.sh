#!/usr/bin/env bash
# Run vncntlabs/google-jobs-scraper with the company roll-up (needs APIFY_TOKEN).
set -euo pipefail
: "${APIFY_TOKEN:?set APIFY_TOKEN}"
RUN=$(curl -s -X POST "https://api.apify.com/v2/acts/vncntlabs~google-jobs-scraper/runs?token=$APIFY_TOKEN&waitForFinish=240" \
  -H 'Content-Type: application/json' \
  -d '{"queries":["registered nurse"],"locations":["Columbus, OH"],"maxJobsPerSearch":100,"companyRollup":true,"companyRollupMinJobs":2}')
DS=$(echo "$RUN" | python3 -c 'import json,sys; d=json.load(sys.stdin)["data"]; print(d["defaultDatasetId"])')
curl -s "https://api.apify.com/v2/datasets/$DS/items?token=$APIFY_TOKEN" | python3 -c 'import json,sys; [print(json.dumps(c)) for c in json.load(sys.stdin) if c.get("type") == "company"]'
