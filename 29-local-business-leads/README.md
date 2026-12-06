# 29 · Local Business Leads: Google Maps leads without running a browser scraper

You want a list of plumbers, dentists or roofers in a city with phone numbers, websites and ratings, and you don't want to babysit a headless browser that scrolls Google Maps for 20 minutes and breaks when the page changes. This Actor reads a licensed, regularly refreshed Google Business Profile database instead, so a city comes back in seconds. Filters run at the source (rating, reviews, claimed or unclaimed profile, website or no website), and you only pay for the businesses that match.

- **Actor:** [`vncntlabs/local-business-leads`](https://apify.com/vncntlabs/local-business-leads)
- **Price:** $0.005 per run, $0.002 per business delivered. Business emails (optional) are included in the lead price.

Measured run (Dec 6, 2026, `test-inputs/29-local-business-leads.json`, run `eQaBsbiMAWtCAAFeO`): plumbers within 15 km of Phoenix, AZ with **no website** and an **unclaimed** Google profile. 21 matched, 20 delivered (the limit), 19 with a phone number, done in about 4 seconds. Top of the list: Vaughan Family Water Heaters (4.8 stars, 140 reviews), Donald & Sons Water Heaters LLC (4.8, 131) and Dennis & Sons Plumbers in Tempe (4.8, 128). Busy, well-reviewed shops with no site and nobody managing the profile. That's $0.045 at the prices above.

The prefilled run (dentists in Austin, TX, 50 leads, run `bDszNY46Dri0nSJFe` on Nov 27, 2026) finished in about 4.5 seconds with all 50 having a phone number and a website: $0.105.

Data: public Google Business Profile data through DataForSEO's licensed Business Listings database (a refreshed snapshot, every row has `lastUpdated`). Business data only, no reviewer or owner data. If you contact these businesses, follow CAN-SPAM, CASL, GDPR/PECR as they apply to you. Opt-out requests: hello@vncntlabs.com. Not affiliated with Google.

## Quick start

```bash
export APIFY_TOKEN=...     # your Apify token
python python_example.py   # no-website + unclaimed plumbers in Phoenix (web design / local SEO prospects)
node node_example.mjs      # dentists in Austin rated 3.9 or lower, worst first (reputation prospects)
bash curl.sh               # the prefilled run: 50 dentists in Austin with phone and website
```

`python python_example.py ../test-inputs/29-local-business-leads.json` runs the same input from the file. Each run also writes one free summary row per location (`type: "location"`) with how many businesses matched; the examples print or skip it.

## MCP

```json
{ "mcpServers": { "apify": { "url": "https://mcp.apify.com?tools=vncntlabs/local-business-leads" } } }
```
