"""05: Phrase finder. Which YouTube videos say a phrase, and at what second (plain text matching on captions).
Actor: https://apify.com/vncntlabs/youtube-transcript-scraper
Run:   APIFY_TOKEN=... python phrase_finder.py [phrase] [search terms]
Cost:  $0.005 per video scanned (matched or not), videos without captions free. This example scans at most 10 and
       stops after 3 matching videos, so at most $0.05."""
import os
import sys

from apify_client import ApifyClient

phrase = sys.argv[1] if len(sys.argv) > 1 else "Squarespace"
search = sys.argv[2] if len(sys.argv) > 2 else "best website builder"
client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("vncntlabs/youtube-transcript-scraper").call(run_input={
    "findPhrase": phrase,
    "phraseSearchKeywords": [search],   # leave out to search the phrase itself
    "maxVideosToScan": 10,
    "stopAfterMatches": 3,
    "maxMentionsPerVideo": 3,
})
for row in client.dataset(run.default_dataset_id).iterate_items():
    if row["type"] == "mention":
        print(f"{row['timestamp']:>8}  {row['timestampUrl']}\n          {row['snippet'][:100]}")
    elif row["type"] == "phrase_video" and row["status"] != "matched":
        print("  (no mention)" if row["status"] == "no_match" else f"  ({row['status']})", row["title"])
    elif row["type"] == "phrase_summary":
        print(f"\n{row['videosScanned']} scanned, {row['videosMatched']} say '{phrase}', {row['mentions']} caption lines,"
              f" charged ${row['chargedUsd']}")
