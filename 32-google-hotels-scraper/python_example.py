"""Google Hotels prices for Austin, Texas and Times Square, New York, check-in 30 days ahead (2 nights, 2 adults),
with vncntlabs/google-hotels-scraper (DataForSEO's licensed Google Hotels API, no browser)."""
import os

from apify_client import ApifyClient

run_input = {
    "destinations": ["Austin, Texas", "Times Square, New York, NY"],
    "checkInDates": ["+30"],
}

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("vncntlabs/google-hotels-scraper").call(run_input=run_input)
rows = list(client.dataset(run.default_dataset_id).iterate_items())
for s in (r for r in rows if r.get("type") == "search"):
    print(f'{s["destination"]} | check-in {s["checkIn"]} | {s["hotelsDelivered"]} hotels | '
          f'min ${s["minPrice"]} | median ${s["medianPrice"]} | max ${s["maxPrice"]}')
for h in (r for r in rows if r.get("type") == "hotel"):
    price = f'${h["pricePerNight"]}/night' if h.get("pricePerNight") is not None else "no price for these dates"
    print(f'{h["destination"]} | #{h["rank"]} | {h["name"]} | {price}')
