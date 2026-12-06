// Reputation prospects: dentists in Austin rated 3.9 or lower, worst first, with vncntlabs/local-business-leads.
// The rating filter runs at the source, so you only pay for the businesses that match.
import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor("vncntlabs/local-business-leads").call({
  categories: ["dentist"],
  locations: ["Austin, TX"],
  maxRating: "3.9",
  sortBy: "lowest_rating",
  maxLeadsPerLocation: 20,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const b of items) {
  if (b.type === "location") continue; // one free summary row per location
  console.log(b.name, "|", b.phone ?? "no phone", "|", b.website ?? "no website", "|", b.prospectReason);
}
