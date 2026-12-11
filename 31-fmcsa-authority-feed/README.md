# 31 · FMCSA Insurance Lapse & New Authority Feed: trucking carriers by event

Truck insurance agents, factoring companies and dispatch services want to know which carriers just lost their operating authority because their insurance was cancelled, and which just got new authority. FMCSA publishes both in its Motus datasets on data.transportation.gov, but the data sits in several large history files. This Actor joins them and returns one row per event: `insurance_lapsed` (with the last insurer and cancel date when the insurance history has them), `insurance_reinstated` and `new_authority`.

- **Actor:** [`vncntlabs/fmcsa-authority-feed`](https://apify.com/vncntlabs/fmcsa-authority-feed)
- **Price:** $0.005 per run plus $0.004 per delivered event. A run with nothing new costs the $0.005.

Measured runs (Dec 10, 2026, build 1.0.6):

- The prefilled input (new feed, look back 3 days, all states and event types): 813 events in about 8 seconds. 363 insurance lapses (288 with a last insurer), 9 reinstatements, 441 new authorities. The same feed run again straight away returned 0 events.
- `test-inputs/31-fmcsa-authority-feed.json` (Texas lapses only, run `OJqCDiPzbX8eQU8s4`): 52 events in about 6 seconds, 44 with an insurer. As a customer that is 1 run + 52 events = $0.213.

A feed name remembers what it already reported, so use a new `feedName` for a fresh list and keep the same one for a daily schedule. The examples use their own feed names, so running one a second time right away prints 0 events. Set `saveFeedState` to false for a dry run that doesn't change the feed.

Data: FMCSA Motus datasets on data.transportation.gov. The data is a snapshot, dates only (no time of day), and a cancelled filing is not proof a carrier has no coverage today. Business phone is off by default and policy numbers are never returned. Not affiliated with FMCSA or the U.S. DOT.

## Quick start

```bash
export APIFY_TOKEN=...     # your Apify token
python python_example.py   # Texas insurance lapses from the last 3 days, with the insurer
node node_example.mjs      # new authorities in California and Florida
bash curl.sh               # the prefilled run: every event from the last 3 days, all states (counts and first 10)
```

`python python_example.py ../test-inputs/31-fmcsa-authority-feed.json` runs the same input from the file.

## MCP

```json
{ "mcpServers": { "apify": { "url": "https://mcp.apify.com?tools=vncntlabs/fmcsa-authority-feed" } } }
```
