"""Plumbers in Phoenix with no website and an unclaimed Google profile: a prospect list for web design
and local SEO agencies, with vncntlabs/local-business-leads (Google Maps business data, no browser)."""
import json
import os
import sys

from apify_client import ApifyClient

run_input = {
    "categories": ["plumber"],
    "locations": ["Phoenix, AZ"],
    "radiusKm": 15,
    "onlyWithoutWebsite": True,
    "onlyUnclaimed": True,
    "maxLeadsPerLocation": 20,
}
if len(sys.argv) > 1:
    run_input = json.load(open(sys.argv[1]))

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("vncntlabs/local-business-leads").call(run_input=run_input)
for r in client.dataset(run.default_dataset_id).iterate_items():
    if r.get("type") == "location":  # one summary row per location, never charged
        print(f'# {r["location"]}: {r["delivered"]} delivered of {r["totalAvailable"]} matching, status {r["status"]}')
        continue
    claimed = "claimed" if r.get("isClaimed") else "unclaimed"
    stars = f'{r["rating"]} stars, {r.get("reviews") or 0} reviews' if r.get("rating") is not None else "no reviews yet"
    print(f'{r.get("name")} | {r.get("phone") or "no phone"} | {r.get("city")} | {stars} | '
          f'{claimed} | website: {r.get("website") or "none"}')
