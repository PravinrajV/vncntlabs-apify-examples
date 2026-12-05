# 28 · UK Visa Sponsor Checker: check employer names against the Home Office register

You've got a list of employers and want to know which ones can sponsor a UK work visa. The Home Office register has about 140,000 rows, and the names rarely match how you typed them ("Ltd" vs "Limited", "&" vs "and", a typo, a trading name). This Actor checks the whole list in one run: each name gets the closest register entry, a confidence score from 0 to 100, town, visa routes and rating. It can also browse the register by town, route or rating, or run a named monitor that returns only sponsors added, removed or changed since its last run.

- **Actor:** [`vncntlabs/uk-visa-sponsors`](https://apify.com/vncntlabs/uk-visa-sponsors)
- **Price:** $0.005 per successful run, $0.001 per name checked, $0.0005 per sponsor listed, $0.002 per change found.

Measured run (Dec 5, 2026, `test-inputs/28-uk-visa-sponsors.json`, 5 names, run `C2YJuvwuhBdgkrs9U`): finished in about 7 seconds against the register GOV.UK published on Dec 4 (127,499 sponsors). "Deloite LLP" matched Deloitte LLP at 93.3, "google uk" matched Google (UK) Limited at 100, "Rols Royce" matched Rolls-Royce plc at 95.2, "Bupa Care Services Ltd | Leeds" matched the Leeds entry at 100, and "Acme Widgets Ltd" came back as not a sponsor (closest name scored 81.8, under the default 88). That's $0.01 at the prices above.

Data: UK Home Office, Register of licensed sponsors: workers, read fresh from GOV.UK on every run. Contains public sector information licensed under the Open Government Licence v3.0. Not affiliated with the Home Office or GOV.UK. A licence means the employer can sponsor some roles, not that it will sponsor yours.

## Quick start

```bash
export APIFY_TOKEN=...   # your Apify token
python python_example.py   # check 5 messy employer names
node node_example.mjs      # daily change feed for Manchester care sponsors (first run = baseline)
bash curl.sh               # browse: London, Skilled Worker, B rating
```

## MCP

```json
{ "mcpServers": { "apify": { "url": "https://mcp.apify.com?tools=vncntlabs/uk-visa-sponsors" } } }
```
