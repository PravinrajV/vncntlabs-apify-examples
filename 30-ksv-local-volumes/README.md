# 30 · Keyword Search Volume, Local volumes mode: city-level Google volume in one table

Country-level search volume doesn't tell a local business whether Columbus or Dayton is worth the next landing page. Turn on `localVolumes` in the Keyword Search Volume Actor, give it one keyword list (25 to 700 keywords) and a list of places, and it returns every keyword in every place side by side, plus a ranking of the places by total demand. Places can be cities, states, counties or Google metro areas (DMAs).

- **Actor:** [`vncntlabs/keyword-search-volume`](https://apify.com/vncntlabs/keyword-search-volume)
- **Price (Local volumes):** no new events. Keyword batch, $0.05 per place that returns at least one keyword with a volume (one Google request per place). Google volume, $0.003 per keyword and place pair with a volume. Below-threshold cells, places that fail and places still in the queue are free.
- **Needs:** a paid Apify plan, and at least 25 keywords.

Measured run (Dec 5, 2026, run `NJv7ibpC5vbvCe45k`, same input as `input.json`): 30 home-service keywords in Columbus, Dayton and Delaware, Ohio. Finished in about 60 seconds, all 90 keyword and place pairs came back with a volume. City ranking: Columbus, Ohio 10,030 (68.9%), Dayton, Ohio 3,660 (25.2%), Delaware, Ohio 860 (5.9%). Charged 3 keyword batches + 90 Google volumes = $0.42.

Output rows: `local_ranking` (one per place, ranked), `local_keyword` (one per keyword, every place side by side), `local_cell` (one keyword in one place, with CPC, competition, top-of-page bids and monthly history). The city x keyword table as a spreadsheet is `LOCAL_TABLE.csv` in the run's key-value store.

Timing: this mode uses Google's standard queue through DataForSEO, which they quote at up to 1 to 3 hours. In a Dec 5, 2026 test of 10 requests, all came back in 12 to 53 seconds. If a place isn't back before the run stops waiting, resurrect the run later and it collects the rest without posting it again.

Place names: write them with the state, like `Columbus, OH`. A bare `Columbus` or `Springfield` fits several places, so the run stops before spending anything and lists the matches with their codes. Add `metro` for a Google metro area, e.g. `Columbus, OH metro`.

Data: Google Ads (Keyword Planner) search volume estimates through DataForSEO. 10 is the smallest figure Google reports here. Not affiliated with Google.

## Quick start

```bash
export APIFY_TOKEN=...     # your Apify token

# Free: read the finished Dec 5 run above (works with the token of the account that owns it)
python python_example.py --read-run NJv7ibpC5vbvCe45k
bash curl.sh

# Paid: start a new Local volumes run with input.json (30 keywords x 3 cities, $0.42)
python python_example.py
```

`curl.sh` reads the dataset and `LOCAL_TABLE.csv` of run `NJv7ibpC5vbvCe45k` by default. The POST that starts a new run is in the same file, commented out, so running the script doesn't spend anything by accident.

## MCP

```json
{ "mcpServers": { "apify": { "url": "https://mcp.apify.com/?tools=vncntlabs/keyword-search-volume" } } }
```

Then ask something like *"Get city-level Google search volume for these 30 home-service keywords in Columbus, Dayton and Delaware, Ohio, and rank the cities."*
