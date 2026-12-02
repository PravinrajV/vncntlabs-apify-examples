# 26 · Google Jobs Scraper: companies that are hiring

A job post is a buying signal, but a job search gives you job rows, not companies. Turn on the company roll-up and the same run also returns one row per hiring company: how many jobs it posted, which titles and places, how many are recent or remote, the job boards and applicant tracking system it posts through, and its own website domain when a direct apply link proves it.

- **Actor:** [`vncntlabs/google-jobs-scraper`](https://apify.com/vncntlabs/google-jobs-scraper)
- **Price:** $0.005 start, $0.003 per search that returns jobs, $0.002 per job. Company rows are free.
- **Site:** https://vncntlabs.com/tools/google-jobs-scraper/

Measured runs (Dec 2, 2026):
- `data engineer` + `devops engineer` in Austin, TX and Denver, CO, 50 jobs per search: about a minute, 164 jobs, 147 companies, 13 with a verified company domain. About $0.35 at the prices above.
- `registered nurse` in Columbus, OH, 100 jobs, companies with 2+ jobs only: 97 jobs, 15 companies, 13 of them with a verified domain (Trinity Health with 8 jobs on top).

The domain is left empty when the company only posts through job boards (LinkedIn, Indeed...) or an applicant tracking system (Workday, Greenhouse...), and `companyDomainSource` says why. No recruiter or contact names are returned.

Licensed SERP data. Not affiliated with Google.

## Quick start

```bash
export APIFY_TOKEN=...   # your Apify token
python python_example.py   # nurses in Columbus, companies with 2+ jobs
node node_example.mjs      # data + devops engineers in two cities
bash curl.sh
```

## MCP

```json
{ "mcpServers": { "apify": { "url": "https://mcp.apify.com?tools=vncntlabs/google-jobs-scraper" } } }
```
