---
layout: page
title: "Transcribe a local audio or video file through an API, without a public link"
description: "Upload an MP3, M4A or MP4 from your computer to your own Apify storage and transcribe it to text and subtitles. Python and Node.js examples, and the restricted-storage setting."
---

**Short answer:** upload the file to a key-value store in your own Apify account, then pass
the record's URL in `files` and the store's ID in `filesStore`. The recording never needs a
public link. In the Apify Console you can do the same from the input form: open
**Or upload audio / video files** and choose the file.

```python
import mimetypes, os
from decimal import Decimal
from pathlib import Path
from urllib.parse import quote
from apify_client import ApifyClient

path = Path("interview.m4a")
client = ApifyClient(os.environ["APIFY_TOKEN"])

store = client.key_value_stores().get_or_create()
client.key_value_store(store.id).set_record(
    path.name, path.read_bytes(),
    content_type=mimetypes.guess_type(path.name)[0] or "application/octet-stream",
)

run = client.actor("andronixmd/speech-to-text-transcriber").call(
    run_input={
        "files": [f"https://api.apify.com/v2/key-value-stores/{store.id}/records/{quote(path.name)}"],
        "filesStore": store.id,
    },
    max_total_charge_usd=Decimal("1.00"),  # a spending cap for the run, not the price
)
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("error") or item["text"])
```

The full scripts are
[`python/transcribe_local_file.py`](https://github.com/andronixmd/speech-to-text-api-examples/blob/main/python/transcribe_local_file.py)
and
[`node/transcribe-local-file.mjs`](https://github.com/andronixmd/speech-to-text-api-examples/blob/main/node/transcribe-local-file.mjs).

## Why `filesStore`

If your Apify account restricts storage access (**Settings > Login & Privacy > General
resource access: Restricted**), a run cannot read your uploads on its own. `filesStore`
names the store it may read. Without it, the row shows "the uploaded file could not be
read" and is not charged.

## Where the file stays

The file stays in a key-value store of your own account. The store in the example has no
name, so Apify deletes it after your plan's data-retention period. To transcribe the
audio, the Actor sends it to the speech-to-text provider.

## Price

An uploaded file costs the same as a link: $0.01 per started audio minute on Apify's Free
plan, plus $0.005 once per run, or $0.015 per minute with speaker labels
([Speaker labels]({{ "/docs/speaker-diarization-api.html" | relative_url }})). Storage is
billed by Apify under your plan.

[Open the Speech to Text Actor on Apify](https://apify.com/andronixmd/speech-to-text-transcriber)
