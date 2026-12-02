"""Companies hiring registered nurses in Columbus, OH (2+ jobs each), with vncntlabs/google-jobs-scraper."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("vncntlabs/google-jobs-scraper").call(run_input={
    "queries": ["registered nurse"],
    "locations": ["Columbus, OH"],
    "maxJobsPerSearch": 100,
    "companyRollup": True,
    "companyRollupMinJobs": 2,
})
for c in client.dataset(run.default_dataset_id).iterate_items():
    if c.get("type") != "company":
        continue
    print(c["companyRank"], c["company"], c["jobRows"], "jobs |", c.get("companyDomain") or "-",
          "|", c["companyDomainSource"])
