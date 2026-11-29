# 25 · Review Monitor: Tripadvisor search

No Tripadvisor link for the hotel or restaurant? Search by name and city, get the matching places with their exact Tripadvisor path, rating and review count, then reviews for the ones you pick. Reviews always go by the path, never by keyword.

- **Actor:** [`vncntlabs/review-monitor`](https://apify.com/vncntlabs/review-monitor)
- **Price:** $0.005 start, $0.001 per listed place or reviewed business, $0.0005 per review. Search rows, failed searches and places that can't be found are free.
- **Site:** https://vncntlabs.com/tools/review-monitor/

Measured run (Nov 29, 2026): 3 searches (a London restaurant, a Chicago hotel, a Paris restaurant), 21 places listed, 20 reviews for the top match of each, 43 seconds, $0.056. All 60 review links carried the searched place's Tripadvisor id.

Licensed DataForSEO data. Not affiliated with Tripadvisor.

## Quick start

```bash
export APIFY_TOKEN=...   # your Apify token
python python_example.py   # search two places, reviews for the top match of each
node node_example.mjs      # list pizza places in London (no reviews)
bash curl.sh
```

`reviewsForTopPlaces` is 0 by default, so a search only lists places. Copy the `tripadvisorPath` values you want into `tripadvisorUrls` and set `onlyNewReviews: true` to monitor them on a schedule.

## MCP

```json
{ "mcpServers": { "apify": { "url": "https://mcp.apify.com?tools=vncntlabs/review-monitor" } } }
```
