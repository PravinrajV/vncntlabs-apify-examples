"""Check a list of employer names against the UK Home Office sponsor register, with vncntlabs/uk-visa-sponsors."""
import json
import os
import sys

from apify_client import ApifyClient

run_input = {
    "mode": "lookup",
    "companyNames": ["Deloite LLP", "google uk", "Rols Royce", "Bupa Care Services Ltd | Leeds", "Acme Widgets Ltd"],
    "minConfidence": 88,
}
if len(sys.argv) > 1:
    run_input = json.load(open(sys.argv[1]))

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("vncntlabs/uk-visa-sponsors").call(run_input=run_input)
for r in client.dataset(run.default_dataset_id).iterate_items():
    if r.get("isLicensedSponsor"):
        m = r["match"]
        flag = " (ambiguous)" if r.get("ambiguous") else ""
        print(f'{r["input"]!r} -> {r["matchedName"]} | {r["confidence"]} {r["matchMethod"]}{flag} | {m.get("town")} | {", ".join(m["routes"])} | {", ".join(m["ratings"])}')
    else:
        print(f'{r["input"]!r} -> not a licensed sponsor (closest: {r.get("closestName")}, {r.get("confidence")})')
