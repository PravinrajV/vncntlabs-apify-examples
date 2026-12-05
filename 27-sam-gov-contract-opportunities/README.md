# 27 · SAM.gov Contract Opportunities: federal bids by NAICS and keyword

Checking SAM.gov by hand every morning is slow, and the official API needs a key tied to a SAM.gov account. This Actor reads SAM.gov's own public Contract Opportunities extract (the nightly file on the Data Services page), filters it by keyword, NAICS prefix, set-aside, state, agency and posted window, and returns open notices with days left and a link to the notice. Turn on **Only new** with a monitor name and a daily schedule gives you just the notices you haven't seen.

- **Actor:** [`vncntlabs/sam-gov-contract-opportunities`](https://apify.com/vncntlabs/sam-gov-contract-opportunities)
- **Price:** $0.005 per run that returns results, $0.001 per opportunity. Runs that match nothing aren't charged.

Measured run (Dec 3, 2026, prefilled input, NAICS 5415, last 14 days, first 50): finished in about 2 seconds. 5,653 notices in the window, 71 under NAICS 5415, 20 already closed, so it returned the first 50 open ones ($0.055 at the prices above). First rows: a State Department facial recognition system (541511, 8.3 days left), a VA PACT Act product sustainment notice (541512), an EPA digital pesticide labeling platform pilot (small business set-aside).

No SAM.gov login, no API key. Not affiliated with SAM.gov or GSA. Always check amendments on the `samUrl` page before you bid.

## Quick start

```bash
export APIFY_TOKEN=...   # your Apify token
python python_example.py   # open IT services notices (NAICS 5415), last 14 days
node node_example.mjs      # janitorial/custodial notices, only new since last run
bash curl.sh
```

## MCP

```json
{ "mcpServers": { "apify": { "url": "https://mcp.apify.com?tools=vncntlabs/sam-gov-contract-opportunities" } } }
```
