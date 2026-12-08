"""City-level Google search volume for local SEO with vncntlabs/keyword-search-volume (Local volumes mode).
One keyword list, several cities: every keyword in every city side by side, plus a ranking of the cities.

Actor: https://apify.com/vncntlabs/keyword-search-volume
Run:   APIFY_TOKEN=... python python_example.py                    # starts a NEW run: 30 keywords x 3 cities, $0.42
       APIFY_TOKEN=... python python_example.py --read-run RUN_ID  # free: read the results of a finished run
       APIFY_TOKEN=... python python_example.py --read-run NJv7ibpC5vbvCe45k   # the Dec 5, 2026 run from the tutorial
"""
import os
import sys

from apify_client import ApifyClient

# Local volumes needs at least 25 keywords (up to 700) and a paid Apify plan.
KEYWORDS = [
    "emergency plumber", "plumber", "water heater repair", "water heater installation", "drain cleaning",
    "sewer line repair", "sump pump installation", "leak detection", "garbage disposal repair", "toilet repair",
    "ac repair", "furnace repair", "hvac company", "air conditioning installation", "heat pump installation",
    "furnace replacement", "duct cleaning", "roof repair", "roof replacement", "roofing contractor",
    "gutter installation", "siding repair", "electrician", "panel upgrade", "generator installation",
    "basement waterproofing", "foundation repair", "mold removal", "water damage restoration",
    "tankless water heater",
]

run_input = {
    "keywords": KEYWORDS,
    "localVolumes": True,
    # Add the state: a bare "Columbus" fits 12 places and stops the run before anything is charged.
    # Add "metro" for a Google metro area (DMA), e.g. "Columbus, OH metro".
    "localLocations": ["Columbus, OH", "Dayton, OH", "Delaware, OH"],
}

client = ApifyClient(os.environ["APIFY_TOKEN"])

if len(sys.argv) == 3 and sys.argv[1] == "--read-run":
    run = client.run(sys.argv[2]).get()
else:
    run = client.actor("vncntlabs/keyword-search-volume").call(run_input=run_input)

rows = list(client.dataset(run.default_dataset_id).iterate_items())

print("City ranking (total monthly searches across the keyword list)")
for r in rows:
    if r["type"] == "local_ranking":
        print(f'  {r["localRank"]}. {r["localLocation"]}: {r["totalSearchVolume"]:,} ({r["shareOfDemandPct"]}%)')

print("\nKeyword by city")
for r in rows:
    if r["type"] == "local_keyword":
        cities = " | ".join(f"{city}: {vol}" for city, vol in r["volumesByLocation"].items())
        print(f'  {r["keyword"]}: {cities}')

# Each local_cell row is one keyword in one city, with CPC, competition, top-of-page bids and monthly history.
# The same city x keyword table as a spreadsheet is LOCAL_TABLE.csv in the run's key-value store:
table = client.key_value_store(run.default_key_value_store_id).get_record("LOCAL_TABLE.csv")
if table:
    text = table["value"]
    text = text.decode() if isinstance(text, bytes) else text
    print("\nLOCAL_TABLE.csv (first 4 lines)")
    for line in text.splitlines()[:4]:
        print("  " + line)
