#!/usr/bin/env bash
# City-level Google search volume (Local volumes mode) with vncntlabs/keyword-search-volume.
# Actor: https://apify.com/vncntlabs/keyword-search-volume
#
# 1) Start a NEW Local volumes run and wait for the rows (PAID: 30 keywords x 3 cities = $0.42 at current prices).
#    Needs a paid Apify plan and at least 25 keywords. Uncomment to use it:
#
# curl -sS -X POST "https://api.apify.com/v2/acts/vncntlabs~keyword-search-volume/run-sync-get-dataset-items?timeout=300" \
#   -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
#   -d @input.json
#
# 2) Default below: read the results of the finished Dec 5, 2026 run NJv7ibpC5vbvCe45k (free, nothing new is run).
#    Pass another finished run's dataset and key-value store ids to read that run instead:
#    bash curl.sh DATASET_ID KV_STORE_ID
set -euo pipefail
: "${APIFY_TOKEN:?set APIFY_TOKEN first}"
DATASET_ID="${1:-AuTwF8IgxwNPUHuVK}"        # dataset of run NJv7ibpC5vbvCe45k
KV_STORE_ID="${2:-xETHVu9u22dmHHnQY}"       # key-value store of run NJv7ibpC5vbvCe45k

echo "City ranking"
curl -sS -H "Authorization: Bearer $APIFY_TOKEN" \
  "https://api.apify.com/v2/datasets/$DATASET_ID/items?clean=true" \
  | python3 -c 'import json,sys; [print(r["localRank"], r["localLocation"], r["totalSearchVolume"], r["shareOfDemandPct"]) for r in json.load(sys.stdin) if r.get("type") == "local_ranking"]'

echo
echo "LOCAL_TABLE.csv"
curl -sS -H "Authorization: Bearer $APIFY_TOKEN" \
  "https://api.apify.com/v2/key-value-stores/$KV_STORE_ID/records/LOCAL_TABLE.csv"
