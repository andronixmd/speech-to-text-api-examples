"""Create SRT and VTT subtitle files from an audio or video URL.

Usage: python subtitles.py [URL]
Writes subtitles-000.srt and subtitles-000.vtt (one pair per input URL) to the current folder.
"""
import os
import sys
from decimal import Decimal
from pathlib import Path

from apify_client import ApifyClient

ACTOR = "andronixmd/speech-to-text-transcriber"
SAMPLE = "https://storage.googleapis.com/cloud-samples-data/speech/commercial_mono.wav"

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "urls": sys.argv[1:] or [SAMPLE],
    "timestamps": "segment",       # "word" adds word-level timing
    "subtitleProfile": "standard",  # "short" makes shorter lines for vertical video
}
run = client.actor(ACTOR).call(run_input=run_input, max_total_charge_usd=Decimal("1.00"), logger=None)

for index, item in enumerate(client.dataset(run.default_dataset_id).iterate_items()):
    if item.get("error"):
        print(f"FAILED {item.get('url')}: {item['error']}")
        continue
    for extension in ("srt", "vtt"):
        path = Path(f"subtitles-{index:03d}.{extension}")
        path.write_text(item[extension], encoding="utf-8")
        print(f"saved {path}")
