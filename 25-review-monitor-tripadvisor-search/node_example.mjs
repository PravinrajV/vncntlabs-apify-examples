// Find places on Tripadvisor by name with vncntlabs/review-monitor, then get reviews by each place's exact path.
import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor("vncntlabs/review-monitor").call({
  tripadvisorSearch: ["pizza"],
  tripadvisorSearchLocation: "London, United Kingdom",
  maxPlacesPerSearch: 10,
  reviewsForTopPlaces: 0, // list only; re-run the paths you pick in tripadvisorUrls
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const p of items.filter((x) => x.type === "place")) {
  console.log(p.searchRank, p.businessName, p.rating, p.totalReviews, p.tripadvisorPath);
}
