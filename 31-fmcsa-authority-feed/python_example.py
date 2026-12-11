"""Truck insurance lapses in Texas from the last 3 days: who was suspended after an insurance cancellation, and which
insurer cancelled, with vncntlabs/fmcsa-authority-feed (FMCSA data from data.transportation.gov, no browser)."""
import json
import os
import sys

from apify_client import ApifyClient

run_input = {
    "feedName": "example-tx-lapses",   # one name per schedule: the feed remembers what it already sent
    "lookbackDays": 3,
    "states": ["TX"],
    "eventTypes": ["insurance_lapsed"],
}
if len(sys.argv) > 1:
    run_input = json.load(open(sys.argv[1]))

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("vncntlabs/fmcsa-authority-feed").call(run_input=run_input)
rows = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(rows)} events (run {run.id})")
for r in rows:
    insurer = r.get("lastInsurer") or "no insurer on file"
    cancel = r.get("insuranceCancelEffectiveDate") or "?"
    print(f'{r["eventDate"]} | {r["legalName"]} | {r["businessCity"]}, {r["businessState"]} | '
          f'{r["docketNumber"]} | {insurer} | cancel effective {cancel}')
