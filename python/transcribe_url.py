"""Transcribe one audio or video URL to text.

Usage: python transcribe_url.py [URL] [LANGUAGE]
The URL can be a direct MP3, WAV, MP4 or other media file, a Google Drive or Dropbox
share link, or a TikTok or Instagram video page. LANGUAGE is an optional hint such as en or ro.
"""
import os
import sys
from decimal import Decimal

from apify_client import ApifyClient

ACTOR = "andronixmd/speech-to-text-transcriber"
SAMPLE = "https://storage.googleapis.com/cloud-samples-data/speech/commercial_mono.wav"

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {"urls": [sys.argv[1] if len(sys.argv) > 1 else SAMPLE]}
if len(sys.argv) > 2:
    run_input["language"] = sys.argv[2]

# max_total_charge_usd is a spending cap for this run, not the price.
run = client.actor(ACTOR).call(run_input=run_input, max_total_charge_usd=Decimal("0.50"), logger=None)

for item in client.dataset(run.default_dataset_id).iterate_items():
    if item.get("error"):
        print(f"FAILED {item.get('url')}: {item['error']}")
        continue
    print(f"{item['url']} | language {item['language']} | {item['duration_s']} s | engine {item['engine']}")
    print(item["text"])
