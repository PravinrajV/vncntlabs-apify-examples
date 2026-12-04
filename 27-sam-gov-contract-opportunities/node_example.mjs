// Janitorial / custodial federal notices, only the ones new since the last run of this monitor,
// with vncntlabs/sam-gov-contract-opportunities. Schedule it daily for alerts.
import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor("vncntlabs/sam-gov-contract-opportunities").call({
  keywords: ["janitorial", "custodial"],
  postedWithinDays: 30,
  onlyNew: true,
  monitorName: "janitorial-daily",
  maxResults: 100,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} new notices`);
for (const n of items) {
  console.log(n.daysLeft, n.setAside ?? "-", n.agency, "|", n.title.slice(0, 70), "|", n.samUrl);
}
