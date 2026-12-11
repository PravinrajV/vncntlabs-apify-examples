// New trucking authorities in California and Florida from the last 3 days, with vncntlabs/fmcsa-authority-feed.
// Each event comes once per feed name, so a daily schedule gives you only what is new.
import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor("vncntlabs/fmcsa-authority-feed").call({
  feedName: "example-ca-fl-new-authority",
  lookbackDays: 3,
  states: ["CA", "FL"],
  eventTypes: ["new_authority"],
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} new authorities (run ${run.id})`);
for (const c of items) {
  console.log(c.eventDate, "|", c.legalName, "|", c.businessCity + ", " + c.businessState, "|", c.docketNumber, "|", c.authorityType);
}
