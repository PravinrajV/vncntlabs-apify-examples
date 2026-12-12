# VNCNT Labs Apify examples

Minimal, runnable code for calling VNCNT Labs tools through the Apify API. The numbered folders have the same call four ways: curl, Python (`apify-client`), Node.js (`apify-client`) and, where the tutorial uses it, an n8n workflow. The `mcp/` folder connects Claude, ChatGPT, Cursor or VS Code to the same tools through Apify's MCP server.

## All 45 tools

Every tool runs the same way: send its input as JSON and get rows back. The example folders cover these tools in depth. For the rest, use the generic call below with the input from the tool's input schema page.

| Tool | Group | Price | Example |
|---|---|---|---|
| [Keyword Search Volume (Google Keyword Planner data)](https://apify.com/vncntlabs/keyword-search-volume) | SEO & Search Data | $0.003 per Google keyword ($0.004 Amazon, + $0.05 per batch) | [01-keyword-search-volume](01-keyword-search-volume) |
| [Keyword Research Tool](https://apify.com/vncntlabs/keyword-ideas) | SEO & Search Data | $0.002 per keyword idea (+ $0.02 per seed/ASIN) | curl below |
| [Website Traffic Checker](https://apify.com/vncntlabs/domain-seo-data) | SEO & Search Data | $0.02 per domain overview ($0.001 per ranked keyword; competitor snapshot $0.12 from Nov 9) | [04-website-traffic-checker](04-website-traffic-checker), [09-competitor-snapshot](09-competitor-snapshot) |
| [Google Trends Scraper & API with Search Volume](https://apify.com/vncntlabs/google-trends-search-volume) | SEO & Search Data | $0.01 per keyword report (+ $0.015 per volume lookup) | [03-google-trends-volume](03-google-trends-volume) |
| [AI Visibility Tracker](https://apify.com/vncntlabs/ai-search-visibility-tracker) | SEO & Search Data | $0.03 per AI answer | curl below |
| [Google Maps Rank Tracker](https://apify.com/vncntlabs/google-maps-rank-tracker) | SEO & Search Data | $0.006 per grid point | curl below |
| [Google Ads Transparency Scraper](https://apify.com/vncntlabs/google-ads-transparency) | SEO & Search Data | $0.001 per ad (+ $0.004 per advertiser) | curl below |
| [Google News Scraper & API](https://apify.com/vncntlabs/google-news-scraper) | SEO & Search Data | $0.0015 per article | curl below |
| [SEO Content Research](https://apify.com/vncntlabs/seo-content-bundle) | SEO & Search Data | $0.05 per report ($0.08 fast mode) | [06-seo-content-research](06-seo-content-research) |
| [Google Rank Tracker](https://apify.com/vncntlabs/google-rank-tracker) | SEO & Search Data | $0.003 per keyword check | curl below |
| [Backlink Checker & Bulk Domain Authority](https://apify.com/vncntlabs/backlink-checker) | SEO & Search Data | $0.0004 per backlink ($0.002 per domain metrics) | curl below |
| [Website SEO Audit: Broken Link & On-Page SEO Checker](https://apify.com/vncntlabs/website-seo-audit) | SEO & Search Data | $0.003 per page audited (+ $0.005 per run) | [10-website-seo-audit](10-website-seo-audit) |
| [Keyword Gap Finder: Competitor Keywords You Don't Rank For](https://apify.com/vncntlabs/keyword-gap-finder) | SEO & Search Data | $0.02 per competitor + $0.001 per keyword (+ $0.005 per run) | [11-keyword-gap-finder](11-keyword-gap-finder) |
| [Google SERP Scraper: Results, People Also Ask & AI Overviews](https://apify.com/vncntlabs/google-serp-scraper) | SEO & Search Data | $0.002 per results page ($0.0012 more in fast mode, + $0.005 per run) | [13-google-serp-scraper](13-google-serp-scraper) |
| [Website Tech Stack Checker](https://apify.com/vncntlabs/website-tech-stack) | SEO & Search Data | $0.02 per domain ($0.05 per find + $0.003/match, + $0.005 per run) | [15-website-tech-stack](15-website-tech-stack) |
| [Bing Search Scraper: Results, Rankings & Related Searches](https://apify.com/vncntlabs/bing-search-scraper) | SEO & Search Data | $0.002 per results page ($0.0012 more in fast mode, + $0.005 per run) | [16-bing-search-scraper](16-bing-search-scraper) |
| [Google AI Mode Scraper: Answers & Competitor Share of Voice](https://apify.com/vncntlabs/google-ai-mode-scraper) | SEO & Search Data | $0.005 per answer + $0.005 per run | [19-google-ai-mode-scraper](19-google-ai-mode-scraper) |
| [PageSpeed vs Competitors: Keyword In, App-Level Blame](https://apify.com/vncntlabs/pagespeed-vs-competitors) | SEO & Search Data | $0.005 start, $0.01 per page audited, $0.02 per keyword compared | [21-pagespeed-vs-competitors](21-pagespeed-vs-competitors) |
| [ASO Keyword Research: Keywords Any App Ranks For](https://apify.com/vncntlabs/aso-keyword-research) | SEO & Search Data | $0.001 per keyword row + $0.02 per app lookup (+ $0.005 per run) | [22-aso-keyword-research](22-aso-keyword-research) |
| [YouTube Video Details: Views, Likes, Channel & Subscribers](https://apify.com/vncntlabs/youtube-video-details) | YouTube Data | $0.005 per video (+ $0.005 per run; missing/private free) | [17-youtube-video-details](17-youtube-video-details) |
| [YouTube Comments Scraper: Top Comments, Likes & Replies](https://apify.com/vncntlabs/youtube-comments-scraper) | YouTube Data | $0.0003 per comment + $0.001 per video (+ $0.005 per run; missing/private free) | [18-youtube-comments-scraper](18-youtube-comments-scraper) |
| [Amazon Offers & Hijacker Monitor: Sellers & Buy Box Alerts](https://apify.com/vncntlabs/amazon-offers-monitor) | Seller Tools | $0.01 per ASIN checked (+ $0.005 per run; ASINs with no offer data free) | [23-amazon-offers-monitor](23-amazon-offers-monitor) |
| [KDP Category Picker: 3 Best Winnable Book Categories](https://apify.com/vncntlabs/kdp-category-finder) | Seller Tools | $0.15 per report (no books or no checked category: free) | [24-kdp-category-picker](24-kdp-category-picker) |
| [Trademark Checker](https://apify.com/vncntlabs/pod-trademark-checker) | Seller Tools | $0.003 per phrase checked ($0.01 per listing) | curl below |
| [Google Shopping Scraper](https://apify.com/vncntlabs/google-shopping-scraper) | Seller Tools | $0.002 per product ($0.01 with all offers) | curl below |
| [AI Image Upscaler for Print](https://apify.com/vncntlabs/print-ready-upscaler) | Seller Tools | $0.06 per image ($0.10 over 40 MP) | curl below |
| [PNG to SVG Converter](https://apify.com/vncntlabs/png-to-svg-vectorizer) | Seller Tools | $0.02 per image | curl below |
| [Amazon Book & T-Shirt Niche Analyzer](https://apify.com/vncntlabs/amazon-book-tshirt-niche-analyzer) | Seller Tools | $0.15 per niche report | [07-amazon-niche-analyzer](07-amazon-niche-analyzer) |
| [Amazon Product Scraper](https://apify.com/vncntlabs/amazon-product-scraper) | Seller Tools | $0.001 per product ($0.003 with ASIN details) | curl below |
| [Amazon Best Sellers, New Releases & Movers Scraper](https://apify.com/vncntlabs/amazon-best-sellers) | Seller Tools | $0.002 per product ($0.005 with full details) | [08-amazon-best-sellers](08-amazon-best-sellers) |
| [Google Images Scraper + Google Lens Reverse Image Search](https://apify.com/vncntlabs/google-images-scraper) | Seller Tools | $0.0004 per image ($0.004 per reverse search) | curl below |
| [Shopify Products Scraper: Prices, Variants, Stock & Launches](https://apify.com/vncntlabs/shopify-products-scraper) | Seller Tools | $0.0005 per product (+ $0.005 per run) | [12-shopify-products-scraper](12-shopify-products-scraper) |
| [YouTube Transcript Scraper](https://apify.com/vncntlabs/youtube-transcript-scraper) | YouTube Data | $0.005 per transcript ($0.008 fast mode; videos without captions free) | [05-youtube-transcripts](05-youtube-transcripts) |
| [YouTube Search & Comments Scraper](https://apify.com/vncntlabs/youtube-search-scraper) | YouTube Data | $0.0005 per video (+ $0.001 per search page) | curl below |
| [Local Business Leads from Google Maps](https://apify.com/vncntlabs/local-business-leads) | Local & Market Data | $0.002 per lead (+ $0.005 per run) | [29-local-business-leads](29-local-business-leads) |
| [Website Contact Scraper: Business Emails, Phones & Socials](https://apify.com/vncntlabs/website-contact-scraper) | Local & Market Data | $0.002 per website with contacts (+ $0.005 per run) | [14-website-contact-scraper](14-website-contact-scraper) |
| [Compare Reviews Across Trustpilot, Google and Tripadvisor](https://apify.com/vncntlabs/review-monitor) | Local & Market Data | $0.0005 per review (+ $0.001 per business, including comparison rows and Tripadvisor search places) | [25-review-monitor-tripadvisor-search](25-review-monitor-tripadvisor-search) |
| [Trustpilot Company Comparison: Ratings, Replies & Trend](https://apify.com/vncntlabs/trustpilot-company-comparison) | Local & Market Data | $0.005 start, $0.001 per comparison row or search hit, $0.0005 per review | [20-trustpilot-company-comparison](20-trustpilot-company-comparison) |
| [Google Play & App Store Reviews Scraper](https://apify.com/vncntlabs/app-reviews-scraper) | Local & Market Data | $0.0001 per Google Play review ($0.00015 App Store) | curl below |
| [Google Jobs Scraper & API](https://apify.com/vncntlabs/google-jobs-scraper) | Local & Market Data | $0.002 per job (company roll-up rows free) | [26-google-jobs-hiring-companies](26-google-jobs-hiring-companies) |
| [Google Hotels Scraper](https://apify.com/vncntlabs/google-hotels-scraper) | Local & Market Data | $0.002 per hotel (+ $0.005 per run) | [32-google-hotels-scraper](32-google-hotels-scraper) |
| [SAM.gov Contract Opportunities: Federal Bids by NAICS & Keyword](https://apify.com/vncntlabs/sam-gov-contract-opportunities) | Local & Market Data | $0.001 per opportunity (+ $0.005 per run with results) | [27-sam-gov-contract-opportunities](27-sam-gov-contract-opportunities) |
| [UK Visa Sponsor Checker: Licensed Sponsors Lookup & Monitor](https://apify.com/vncntlabs/uk-visa-sponsors) | Local & Market Data | $0.001 per name checked, $0.0005 per sponsor listed, $0.002 per change (+ $0.005 per run) | [28-uk-visa-sponsors](28-uk-visa-sponsors) |
| [FMCSA Insurance Lapse & New Authority Feed](https://apify.com/vncntlabs/fmcsa-authority-feed) | Local & Market Data | $0.004 per event (+ $0.005 per run) | [31-fmcsa-authority-feed](31-fmcsa-authority-feed) |
| [eBay, Etsy & Amazon FBA Fee Calculator (MCP + API)](https://apify.com/vncntlabs/shoptrueprofit-fee-mcp) | Fee & Profit | $0.005 per fee calculation | curl below |

Prices are from each tool's Store page on Nov 11, 2026. The Store page is always the current source.

## Example folders

| Folder | Tutorial | Apify Actor |
|---|---|---|
| [`01-keyword-search-volume`](01-keyword-search-volume) | Bulk Google + Amazon keyword search volume ([tutorial](https://dev.to/vncntlabs/bulk-google-amazon-keyword-search-volume-for-about-3-per-1000-keywords-api-n8n-claude-f87)) | [Keyword Search Volume](https://apify.com/vncntlabs/keyword-search-volume) |
| [`02-competitor-seo-report`](02-competitor-seo-report) | A competitor SEO report for any domain (tutorial coming soon) | [Domain SEO Data](https://apify.com/vncntlabs/domain-seo-data) |
| [`03-google-trends-volume`](03-google-trends-volume) | Google Trends with real monthly-search numbers (tutorial coming soon) | [Google Trends with Search Volume](https://apify.com/vncntlabs/google-trends-search-volume) |
| [`04-website-traffic-checker`](04-website-traffic-checker) | Website traffic checker: Google traffic, competitor keywords and SEO competitors for any domain ([tutorial](https://dev.to/vncntlabs/website-traffic-checker-api-plausibleios-google-traffic-competitor-keywords-and-backlinks-for-412j)) | [Domain SEO Data](https://apify.com/vncntlabs/domain-seo-data) |
| [`05-youtube-transcripts`](05-youtube-transcripts) | YouTube transcripts with timestamps from links, keyword searches or channels ([tutorial](https://dev.to/vncntlabs/youtube-transcript-api-full-text-and-timestamps-from-links-keyword-searches-or-channels-for-31kd)) | [YouTube Transcript Scraper](https://apify.com/vncntlabs/youtube-transcript-scraper) |
| [`06-seo-content-research`](06-seo-content-research) | An SEO content-research report per keyword: volume, Google top 10, People Also Ask and YouTube transcripts (tutorial coming soon) | [SEO Content Research](https://apify.com/vncntlabs/seo-content-bundle) |
| [`07-amazon-niche-analyzer`](07-amazon-niche-analyzer) | Amazon niche research for low-content books, Kindle and print-on-demand t-shirts (tutorial coming soon) | [Amazon Book & T-Shirt Niche Analyzer](https://apify.com/vncntlabs/amazon-book-tshirt-niche-analyzer) |
| [`08-amazon-best-sellers`](08-amazon-best-sellers) | Amazon Best Sellers, Hot New Releases and Movers & Shakers for any category, with rank changes (tutorial coming soon) | [Amazon Best Sellers, New Releases & Movers Scraper](https://apify.com/vncntlabs/amazon-best-sellers) |
| [`09-competitor-snapshot`](09-competitor-snapshot) | One-row competitor snapshots: traffic, top keywords, competitors and backlinks per domain (tutorial coming soon) | [Domain SEO Data](https://apify.com/vncntlabs/domain-seo-data) |
| [`10-website-seo-audit`](10-website-seo-audit) | A website SEO audit: broken pages, broken links and on-page issues for a whole site ([tutorial](https://dev.to/vncntlabs/a-website-seo-audit-from-an-api-broken-links-404s-and-on-page-issues-for-3-per-1000-pages-4m0j)) | [Website SEO Audit](https://apify.com/vncntlabs/website-seo-audit) |
| [`11-keyword-gap-finder`](11-keyword-gap-finder) | A keyword gap report: Google keywords your competitors rank for and you don't, or where they outrank you ([tutorial](https://dev.to/vncntlabs/keyword-gap-analysis-from-an-api-competitor-keywords-you-dont-rank-for-about-1-per-1000-lg)) | [Keyword Gap Finder](https://apify.com/vncntlabs/keyword-gap-finder) |
| [`12-shopify-products-scraper`](12-shopify-products-scraper) | Every product from a Shopify store with prices, discounts, stock and launch dates (tutorial coming soon) | [Shopify Products Scraper](https://apify.com/vncntlabs/shopify-products-scraper) |
| [`13-google-serp-scraper`](13-google-serp-scraper) | Google results pages as data: organic rankings, People Also Ask, AI Overviews and the local pack for any city or device (tutorial coming soon) | [Google SERP Scraper](https://apify.com/vncntlabs/google-serp-scraper) |
| [`14-website-contact-scraper`](14-website-contact-scraper) | Business emails, phone numbers, social profiles and contact pages from a list of websites, with the page each email came from (tutorial coming soon) | [Website Contact Scraper](https://apify.com/vncntlabs/website-contact-scraper) |

| [`20-trustpilot-company-comparison`](20-trustpilot-company-comparison) | Compare 2-5 Trustpilot companies side by side: 1-2 star trend, getting-worse flag, weekly velocity and reply rate (tutorial coming soon) | [Trustpilot Company Comparison](https://apify.com/vncntlabs/trustpilot-company-comparison) |
| [`21-pagespeed-vs-competitors`](21-pagespeed-vs-competitors) | Keyword in: audit ranking pages and name the apps that slow you down versus the pages that outrank you (tutorial coming soon) | [PageSpeed vs Competitors](https://apify.com/vncntlabs/pagespeed-vs-competitors) |
| [`22-aso-keyword-research`](22-aso-keyword-research) | Keywords any app ranks for, with estimated volume (DataForSEO), last-checked date, opportunity score and a ready-to-paste iOS keyword field (tutorial coming soon) | [ASO Keyword Research](https://apify.com/vncntlabs/aso-keyword-research) |
| [`23-amazon-offers-monitor`](23-amazon-offers-monitor) | A daily who's-selling-my-ASIN check: one verdict per ASIN (ACT, WATCH, OK), allowlist, baseline first, debounced Buy Box, price floor (tutorial coming soon) | [Amazon Offers & Hijacker Monitor](https://apify.com/vncntlabs/amazon-offers-monitor) |
| [`24-kdp-category-picker`](24-kdp-category-picker) | Niche keyword in: your 3 best relevant, winnable KDP categories with path, #1 and #10 BSR, your landing rank and a reason; confirm mode for daily reads (tutorial coming soon) | [KDP Category Picker](https://apify.com/vncntlabs/kdp-category-finder) |
| [`25-review-monitor-tripadvisor-search`](25-review-monitor-tripadvisor-search) | No Tripadvisor link? Search by name and city: places with exact path, rating and review count, then reviews by path for the ones you pick (tutorial coming soon) | [Review Monitor](https://apify.com/vncntlabs/review-monitor) |
| [`26-google-jobs-hiring-companies`](26-google-jobs-hiring-companies) | Companies that are hiring: one row per company with job count, titles, places and a verified domain when an apply link proves it | [Google Jobs Scraper](https://apify.com/vncntlabs/google-jobs-scraper) |
| [`27-sam-gov-contract-opportunities`](27-sam-gov-contract-opportunities) | Open federal bids from SAM.gov's public nightly extract by keyword, NAICS, set-aside, state and agency, with days left; only-new mode for daily alerts (tutorial coming soon) | [SAM.gov Contract Opportunities](https://apify.com/vncntlabs/sam-gov-contract-opportunities) |
| [`28-uk-visa-sponsors`](28-uk-visa-sponsors) | Employer names in: the matching Home Office licensed sponsor with a 0-100 confidence, town, visa routes and rating; browse by town, route or rating; daily added/removed/changed feed (tutorial coming soon) | [UK Visa Sponsor Checker](https://apify.com/vncntlabs/uk-visa-sponsors) |
| [`29-local-business-leads`](29-local-business-leads) | Google Maps leads without a browser scraper: businesses by category and city with phone, website, rating and claimed status; no-website + unclaimed prospects, low-rated prospects (tutorial coming soon) | [Local Business Leads from Google Maps](https://apify.com/vncntlabs/local-business-leads) |
| [`30-ksv-local-volumes`](30-ksv-local-volumes) | City-level Google search volume for local SEO: one keyword list in several cities, states or metros, a city x keyword table and a ranking of the places (tutorial coming soon) | [Keyword Search Volume](https://apify.com/vncntlabs/keyword-search-volume) |
| [`31-fmcsa-authority-feed`](31-fmcsa-authority-feed) | Trucking carriers whose insurance was just cancelled, with the last insurer and cancel date, reinstatements, and new authorities, by state; each event once per feed name (tutorial coming soon) | [FMCSA Insurance Lapse & New Authority Feed](https://apify.com/vncntlabs/fmcsa-authority-feed) |
| [`32-google-hotels-scraper`](32-google-hotels-scraper) | Google Hotels prices for a city and check-in dates: per-destination min, median and max, then each hotel with rank, nightly price, rating and a Google Hotels link (Python, Node, curl) | [Google Hotels Scraper](https://apify.com/vncntlabs/google-hotels-scraper) |

## Setup

You need an Apify account and an API token (Apify Console > Settings > API & Integrations).

```bash
export APIFY_TOKEN=your_apify_token_here   # or copy .env.example to .env and load it; never commit it

pip install -r requirements.txt             # Python 3.10+
npm install                                 # Node 18+
```

Every example reads the token from the `APIFY_TOKEN` environment variable. Nothing in this repo contains a real token.

## Any tool with curl

Replace `TOOL` with a slug from the table (for example `backlink-checker`) and the body with that tool's input:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/vncntlabs~TOOL/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"targets": ["example.com"]}'
```

Each tool's fields are at `https://apify.com/vncntlabs/TOOL/input-schema`. Sync calls wait up to 300 seconds; for bigger jobs start a run with `POST /v2/acts/vncntlabs~TOOL/runs` and read the dataset when it finishes.

## Run the folder examples

```bash
python 01-keyword-search-volume/python_example.py
node 01-keyword-search-volume/node_example.mjs
./01-keyword-search-volume/curl.sh
```

Each script uses the tutorial's input by default. Pass a JSON file to use your own:

```bash
python 02-competitor-seo-report/python_example.py my-input.json
```

`test-inputs/` holds the smallest useful input for each folder. `scripts/smoke_test.sh` runs all the Python and Node examples with them.

**Note for Python:** `apify-client` 3.x returns a `Run` object, so the dataset ID is `run.default_dataset_id`. Code written for 1.x/2.x uses `run["defaultDatasetId"]` instead.

## n8n

Import `01-keyword-search-volume/n8n-workflow.json` (Workflows > Import from file). Then create a **Header Auth** credential with name `Authorization` and value `Bearer <your token>`, and select it on the HTTP Request node.

## Claude, ChatGPT, Cursor, VS Code (MCP)

The tools are grouped into five hosted MCP servers. Add one URL as a streamable HTTP server and sign in to Apify in the browser, or send your token as a Bearer header.

| Server | Tools | URL |
|---|---|---|
| SEO & Search Data | 19 | `https://mcp.apify.com/?tools=vncntlabs/keyword-search-volume,vncntlabs/keyword-ideas,vncntlabs/domain-seo-data,vncntlabs/google-trends-search-volume,vncntlabs/ai-search-visibility-tracker,vncntlabs/google-maps-rank-tracker,vncntlabs/google-ads-transparency,vncntlabs/google-news-scraper,vncntlabs/seo-content-bundle,vncntlabs/google-rank-tracker,vncntlabs/backlink-checker,vncntlabs/website-seo-audit,vncntlabs/keyword-gap-finder,vncntlabs/google-serp-scraper,vncntlabs/website-tech-stack,vncntlabs/bing-search-scraper,vncntlabs/google-ai-mode-scraper,vncntlabs/pagespeed-vs-competitors,vncntlabs/aso-keyword-research` |
| Seller Tools | 12 | `https://mcp.apify.com/?tools=vncntlabs/pod-trademark-checker,vncntlabs/keyword-ideas,vncntlabs/google-shopping-scraper,vncntlabs/print-ready-upscaler,vncntlabs/png-to-svg-vectorizer,vncntlabs/amazon-book-tshirt-niche-analyzer,vncntlabs/amazon-product-scraper,vncntlabs/google-images-scraper,vncntlabs/amazon-best-sellers,vncntlabs/shopify-products-scraper,vncntlabs/amazon-offers-monitor,vncntlabs/kdp-category-finder` |
| YouTube Data | 5 | `https://mcp.apify.com/?tools=vncntlabs/youtube-transcript-scraper,vncntlabs/youtube-search-scraper,vncntlabs/seo-content-bundle,vncntlabs/youtube-video-details,vncntlabs/youtube-comments-scraper` |
| Local & Market Data | 9 | `https://mcp.apify.com/?tools=vncntlabs/local-business-leads,vncntlabs/website-contact-scraper,vncntlabs/review-monitor,vncntlabs/app-reviews-scraper,vncntlabs/google-jobs-scraper,vncntlabs/google-hotels-scraper,vncntlabs/trustpilot-company-comparison,vncntlabs/sam-gov-contract-opportunities,vncntlabs/uk-visa-sponsors` |
| Fee & Profit | 1 | `https://mcp.apify.com/?tools=vncntlabs/shoptrueprofit-fee-mcp` |

To mix tools, put any `vncntlabs/<tool>` names in one `?tools=` list.

| File | Use it when |
|---|---|
| `mcp/remote-oauth.json` | Your client supports remote MCP servers. You sign in to Apify in the browser, and no token goes in the file. |
| `mcp/remote-bearer.json` | You'd rather use a token. Clients that expand environment variables read `${APIFY_TOKEN}`. Otherwise, paste your token. |
| `mcp/local-stdio.json` | Your client only supports local servers (needs Node 18+). Replace the placeholder token. |
| `gemini-extension.json` | Gemini CLI: `gemini extensions install https://github.com/PravinrajV/vncntlabs-apify-examples` |
| `.claude-plugin/` | Claude Code: `/plugin marketplace add PravinrajV/vncntlabs-apify-examples`, then `/plugin install vncntlabs-tools@vncntlabs` |

Then ask something like *"Get US Google and Amazon search volume for these 40 keywords and sort by volume per KD point."*

## Costs

Every tool is pay per event, and you pay only for results returned, on your own Apify account. You can cap any run with the maximum charge setting (`maxTotalChargeUsd`).

## License

MIT, see [LICENSE](LICENSE). The data comes from the tools' providers under their terms. Not affiliated with Google, Amazon, YouTube, Etsy, eBay, Trustpilot, Tripadvisor or the USPTO.
