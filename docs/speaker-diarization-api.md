---
layout: page
title: "Speaker diarization API: transcribe audio with speaker labels"
description: "Get a transcript that says who said what, from an MP3, MP4 or any audio link, with one API call. Python, Node.js and curl examples, output format and price."
---

**Short answer:** send the recording's link with `"quality": "speakers"`. Each result has
`paragraphs` with a `speaker` label, start and end times, and the text. A `transcript-000.txt`
download in the run's storage has the same transcript with `S1:` style labels.

```bash
export APIFY_TOKEN=...   # free Apify account: Console > Settings > API & Integrations

curl -sS -X POST \
  "https://api.apify.com/v2/acts/andronixmd~speech-to-text-transcriber/run-sync-get-dataset-items?maxTotalChargeUsd=1" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://example.com/interview.mp3"], "quality": "speakers", "language": "en"}'
```

This request waits for the run to finish, so use it for recordings of a few minutes. For a
long interview, use the Python or Node.js client below: it waits as long as the run needs.

## Python

```python
import os
from decimal import Decimal
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("andronixmd/speech-to-text-transcriber").call(
    run_input={"urls": ["https://example.com/interview.mp3"], "quality": "speakers", "language": "en"},
    max_total_charge_usd=Decimal("1.00"),  # a spending cap for the run, not the price
)
for item in client.dataset(run.default_dataset_id).iterate_items():
    if item.get("error"):
        print("FAILED", item["url"], item["error"])
        continue
    for p in item["paragraphs"]:
        start = int(p["start_s"])
        print(f"[{start // 60:02d}:{start % 60:02d}] {p.get('speaker', '?')}: {p['text']}")
```

The full script is
[`python/speaker_labels.py`](https://github.com/andronixmd/speech-to-text-api-examples/blob/main/python/speaker_labels.py),
and the Node.js version is
[`node/speaker-labels.mjs`](https://github.com/andronixmd/speech-to-text-api-examples/blob/main/node/speaker-labels.mjs).

## What comes back

Each paragraph is `{ "start_s", "end_s", "speaker", "text" }`. A new paragraph starts at
every speaker change and after a pause of 2 seconds or more. The same result also has the
plain `text`, timed `segments`, and `srt` and `vtt` subtitles.

## Price

$0.015 per started audio minute with speaker labels on Apify's Free plan, plus $0.005 once
per run. A one-hour interview costs $0.905. A link that cannot be downloaded or
transcribed is not charged. The
[Pricing tab](https://apify.com/andronixmd/speech-to-text-transcriber/pricing) has the
current prices for your plan.

## Good to know

- **Set the language** when you know it. Automatic detection can be wrong on short clips.
- **Long recordings are processed in parts**, and speaker labels are assigned per part.
  Check the labels where one part ends and the next begins.
- **Public links only**, or a file you upload to your own Apify account: see
  [Transcribe a local audio file]({{ "/docs/transcribe-local-audio-file.html" | relative_url }}).

[Open the Speech to Text Actor on Apify](https://apify.com/andronixmd/speech-to-text-transcriber)
