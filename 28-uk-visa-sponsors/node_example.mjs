// Daily change feed: care sponsors in Manchester that were added, removed or changed on the
// Home Office register since the last run of this monitor, with vncntlabs/uk-visa-sponsors.
// The first run saves a baseline and returns nothing. Schedule it once a day after that.
import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor("vncntlabs/uk-visa-sponsors").call({
  mode: "monitor",
  monitorName: "manchester-care-daily",
  towns: ["Manchester"],
  nameContains: ["care"],
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} changes`);
for (const c of items) {
  console.log(c.changeType, "|", c.organisationName, "|", c.town, "|", c.previousRegisterDate, "->", c.registerDate);
}
