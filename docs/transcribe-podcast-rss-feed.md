---
layout: page
title: "Transcribe a podcast RSS feed to text with an API"
description: "Turn the newest episodes of a podcast into text and SRT subtitles from its RSS feed or Apple Podcasts page, and transcribe only new episodes on a schedule."
---

**Short answer:** put the feed URL, or the show's Apple Podcasts page, in `feedUrls` and set
how many of the newest episodes to take with `maxItemsPerSource`. Each episode becomes one
result with the transcript, timestamps and SRT/VTT subtitles.

```python
import os
from decimal import Decimal
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("andronixmd/speech-to-text-transcriber").call(
    run_input={
        "feedUrls": ["https://feeds.simplecast.com/Sl5CSM3S"],
        "maxItemsPerSource": 2,           # the two newest episodes
        "publishedAfter": "2026-10-01",   # optional: leave out older episodes
    },
    max_total_charge_usd=Decimal("3.00"),  # a spending cap for the run, not the price
)
for item in client.dataset(run.default_dataset_id).iterate_items():
    if item.get("error"):
        print("FAILED", item.get("source_url"), item["error"])
        continue
    print(item["episode_title"], item["published_at"], round(item["duration_s"] / 60), "min")
    print(item["text"][:300], "...")
```

The full script is
[`python/podcast_feed.py`](https://github.com/andronixmd/speech-to-text-api-examples/blob/main/python/podcast_feed.py).

## What you can put in `feedUrls`

- an RSS or Atom feed URL;
- an Apple Podcasts show page such as `https://podcasts.apple.com/us/podcast/the-daily/id1200361736`.
  It is resolved to the show's public feed. An episode link (`?i=…`) is not a show: pass
  that episode's audio URL in `urls` instead.

Spotify pages are not supported. Many shows on Spotify also publish a public RSS feed:
use that.

## What each result adds

Besides `text`, `segments`, `paragraphs`, `srt` and `vtt`, each episode row has
`source_url`, `source_title`, `episode_title`, `episode_guid` and `published_at`. The SRT
file is also saved as `transcript-000.srt` in the run's key-value store.

## Only new episodes, on a schedule

Add `"skipPreviouslyProcessed": true` to the input and run it on an
[Apify schedule](https://docs.apify.com/platform/schedules). Each run then transcribes only
the episodes the earlier runs did not deliver; episodes that failed are tried again. Give
each schedule its own `memoryName`, such as `weekly-podcasts`, so two schedules do not share
one memory. A run that finds nothing new is not charged.

## Price

$0.01 per started audio minute on Apify's Free plan, plus $0.005 once per run. A one-hour
episode costs $0.605, or $0.905 with speaker labels (`"quality": "speakers"`). Listing the
feed is free, and an episode that fails is not charged. Start with one or two episodes:
a long back catalogue adds up.

[Open the Speech to Text Actor on Apify](https://apify.com/andronixmd/speech-to-text-transcriber)
