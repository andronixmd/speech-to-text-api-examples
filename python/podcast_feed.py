"""Transcribe the newest episodes of a podcast from its RSS feed.

Usage: python podcast_feed.py FEED_URL [EPISODES]
EPISODES is how many of the newest episodes to transcribe (default 1). A one-hour episode
costs about 60 audio minutes, so start small. Add "skipPreviouslyProcessed": True and a
"memoryName" to a scheduled run to transcribe only new episodes each time.
"""
import os
import sys
from decimal import Decimal

from apify_client import ApifyClient

ACTOR = "andronixmd/speech-to-text-transcriber"

if len(sys.argv) < 2:
    sys.exit("Usage: python podcast_feed.py FEED_URL [EPISODES]")

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "feedUrls": [sys.argv[1]],
    "maxItemsPerSource": int(sys.argv[2]) if len(sys.argv) > 2 else 1,
}
run = client.actor(ACTOR).call(run_input=run_input, max_total_charge_usd=Decimal("3.00"), logger=None)

for item in client.dataset(run.default_dataset_id).iterate_items():
    if item.get("error"):
        print(f"FAILED {item.get('url') or item.get('source_url')}: {item['error']}")
        continue
    print(f"{item['url']} | {round(item['duration_s'] / 60)} min | {len(item['text'].split())} words")
    print(item["text"][:500], "...")
