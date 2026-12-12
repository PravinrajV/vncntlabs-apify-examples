# 32 · Google Hotels Scraper: hotel prices for a city and dates

Hotel owners, travel agencies and travel startups want Google Hotels prices for a destination and dates without opening Google one search at a time. This example runs the Actor's prefilled input: Austin, Texas and Times Square, New York, check-in 30 days ahead, 2 nights, 2 adults.

- **Actor:** [`vncntlabs/google-hotels-scraper`](https://apify.com/vncntlabs/google-hotels-scraper)
- **Price:** $0.005 per run plus $0.002 per hotel delivered with a price for your dates. Hotels that Google lists without a price (sold out or not bookable) are delivered free.

Measured runs:

- Dec 12, 2026, build 1.0.14, run `3uBNsTH5Xvk038vSi` (this folder's `python_example.py`, check-in 2027-01-11): 38 hotel rows in 67 seconds, 20 in Austin and 18 near Times Square, all 38 with a price. Charged 1 start + 38 hotels = $0.005 + $0.076 = **$0.081**. Austin: $43 to $298 a night, median $87. Times Square: $81 to $239, median $158.
- Nov 26, 2026, build 1.0.13, run `RlpcCe60PytTBZnyZ` (check-in 2026-12-26, the week after Christmas): 38 hotel rows in 60 seconds, 30 with a price and 8 near Times Square without one (delivered free). Charged $0.005 + 30 x $0.002 = **$0.065**. Austin median $95, Times Square median $558.

The same Times Square search had a median of $158 a night for a mid January check-in and $558 for the week after Christmas. That is the kind of date comparison this Actor is for: put several dates in `checkInDates` and compare the summary rows.

Prices also move within the same day. The Node example (run `r1NQ0ymiMapTF6ONo`) and the curl example (run `kzXYEtYETgdBPAxVF`) ran 2 and 4 minutes after the Python run with the same input and got a Times Square median of $181 (18 hotels each); Austin came back with 18 and 20 hotels, medians $74 and $97. For tracking, schedule the same input and compare runs, not single numbers.

Data: DataForSEO's licensed Google Hotels API. No browser, proxies or captchas.

## Quick start

```bash
export APIFY_TOKEN=...     # your Apify token
python python_example.py   # the prefilled input: Austin and Times Square, check-in 30 days ahead
node node_example.mjs      # same input, 5 cheapest priced hotels per destination
bash curl.sh               # same input with curl, prints the two summary rows and the first 10 hotels
```

## MCP

```json
{ "mcpServers": { "apify": { "url": "https://mcp.apify.com?tools=vncntlabs/google-hotels-scraper" } } }
```
