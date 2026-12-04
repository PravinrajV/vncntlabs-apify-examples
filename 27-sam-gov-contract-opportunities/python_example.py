"""Open federal IT services notices (NAICS 5415) posted in the last 14 days, with vncntlabs/sam-gov-contract-opportunities."""
import json
import os
import sys

from apify_client import ApifyClient

run_input = {"naicsCodes": ["5415"], "postedWithinDays": 14, "maxResults": 50}
if len(sys.argv) > 1:
    run_input = json.load(open(sys.argv[1]))

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("vncntlabs/sam-gov-contract-opportunities").call(run_input=run_input)
for n in client.dataset(run.default_dataset_id).iterate_items():
    state = (n.get("placeOfPerformance") or {}).get("state") or "-"
    print(n.get("daysLeft"), "days |", n["naicsCode"], "|", state, "|", n["title"][:70], "|", n["samUrl"])
