"""Find places on Tripadvisor by name with vncntlabs/review-monitor, then get reviews by each place's exact path."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("vncntlabs/review-monitor").call(run_input={
    "tripadvisorSearch": [
        "The Langham Chicago | Chicago, Illinois",
        "Le Comptoir du Relais | Paris, France",
    ],
    "maxPlacesPerSearch": 5,
    "reviewsForTopPlaces": 1,      # 0 = list places only
    "maxReviewsPerBusiness": 10,
})
for item in client.dataset(run.default_dataset_id).iterate_items():
    t = item.get("type")
    if t == "place":
        print("listed  ", item["searchRank"], item["businessName"], item.get("rating"), item.get("totalReviews"),
              item["tripadvisorPath"])
    elif t == "business":
        print("reviewed", item.get("businessName"), item.get("status"), item.get("tripadvisorPath"))
    elif t == "review":
        print("   ", item.get("rating"), item.get("publishedAt"), (item.get("text") or "")[:80])
