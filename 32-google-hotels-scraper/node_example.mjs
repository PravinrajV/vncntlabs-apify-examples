// Google Hotels prices for Austin, Texas and Times Square, New York, check-in 30 days ahead (2 nights, 2 adults),
// with vncntlabs/google-hotels-scraper. Prints one summary line per destination and the 5 cheapest priced hotels.
import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor("vncntlabs/google-hotels-scraper").call({
  destinations: ["Austin, Texas", "Times Square, New York, NY"],
  checkInDates: ["+30"],
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const s of items.filter((r) => r.type === "search")) {
  console.log(`${s.destination} | check-in ${s.checkIn} | ${s.hotelsDelivered} hotels | median $${s.medianPrice}`);
  const priced = items
    .filter((h) => h.type === "hotel" && h.destination === s.destination && h.pricePerNight != null)
    .sort((a, b) => a.pricePerNight - b.pricePerNight)
    .slice(0, 5);
  for (const h of priced) console.log(`  $${h.pricePerNight}/night | ${h.name} | rating ${h.rating ?? "n/a"}`);
}
