// Companies hiring data and devops engineers in Austin and Denver, with vncntlabs/google-jobs-scraper.
import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor("vncntlabs/google-jobs-scraper").call({
  queries: ["data engineer", "devops engineer"],
  locations: ["Austin, TX", "Denver, CO"],
  maxJobsPerSearch: 50,
  companyRollup: true,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const c of items.filter((x) => x.type === "company").slice(0, 20)) {
  console.log(c.companyRank, c.company, c.jobRows, c.companyDomain ?? "-", c.companyDomainSource);
}
