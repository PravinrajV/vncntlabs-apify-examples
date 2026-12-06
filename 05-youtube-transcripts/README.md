# 05: YouTube transcripts with timestamps

Get the transcript of any YouTube video, from links, IDs or a keyword search: full text, timestamped segments, caption
language, title and channel. Actor: [YouTube Transcript Scraper](https://apify.com/vncntlabs/youtube-transcript-scraper).
Tutorial: [YouTube transcript API on dev.to](https://dev.to/vncntlabs/youtube-transcript-api-full-text-and-timestamps-from-links-keyword-searches-or-channels-for-31kd).

| File | What it does | Cost at list price (Oct 23, 2026) |
|---|---|---|
| `python_example.py` / `node_example.mjs` | Transcripts of 2 videos by link and by ID, printing the first timestamped lines | $0.01 |
| `rag_chunks.py` | Top 5 videos for a keyword (Shorts skipped), cut into about 60 seconds of speech per chunk, each with a link that opens the video at that second (tested Oct 27, 2026: 164 chunks) | $0.025 |
| `phrase_finder.py` | Phrase finder: which of the top 10 "best website builder" videos say Squarespace, and at what second, with links that open the video there (stops after 3 matching videos; tested Dec 6, 2026: 4 scanned, 3 matched, 62 caption lines) | up to $0.05 |
| `curl.sh` | Top 5 videos for a keyword search (Shorts skipped), full text only | up to $0.025 |
| `mcp.json` | Loads only this Actor into Claude, ChatGPT or Cursor through Apify's MCP server (OAuth sign-in) | per run |

```bash
export APIFY_TOKEN=your_apify_token_here
pip install -r ../requirements.txt   # apify-client 3.x
python python_example.py             # or: python python_example.py my-input.json
python rag_chunks.py
python phrase_finder.py              # or: python phrase_finder.py "Notion" "notion app review"
node node_example.mjs
./curl.sh
```

Prices: $0.005 per transcript delivered, $0.008 per transcript with fast mode on, no start fee. Videos without captions,
missing or private videos are returned with a status row and are not charged. Check the Store page for current prices.

Each video row has `status` (`ok`, `no_captions`, `not_found`, `unavailable`, `error`), `title`, `channelName`, `language`,
`transcript` (full text), `wordCount` and, with `includeSegments` on, `segments` as `{start, duration, end, text}` in seconds.
