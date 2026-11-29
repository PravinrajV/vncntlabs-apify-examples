#!/usr/bin/env bash
# Run vncntlabs/review-monitor with a Tripadvisor search (needs APIFY_TOKEN).
set -euo pipefail
: "${APIFY_TOKEN:?set APIFY_TOKEN}"
RUN=$(curl -s -X POST "https://api.apify.com/v2/acts/vncntlabs~review-monitor/runs?token=$APIFY_TOKEN&waitForFinish=180" \
  -H 'Content-Type: application/json' \
  -d '{"tripadvisorSearch":["pizza"],"tripadvisorSearchLocation":"London, United Kingdom","maxPlacesPerSearch":10}')
DS=$(echo "$RUN" | python3 -c 'import json,sys; d=json.load(sys.stdin)["data"]; print(d["defaultDatasetId"])')
curl -s "https://api.apify.com/v2/datasets/$DS/items?token=$APIFY_TOKEN&fields=type,searchRank,businessName,rating,totalReviews,tripadvisorPath"
