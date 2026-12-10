"""Transcribe a recording with speaker labels (who said what).

Usage: python speaker_labels.py [URL] [LANGUAGE]
Speaker labels use the speaker-label price per minute; see the Actor's Pricing tab.
"""
import os
import sys
from decimal import Decimal

from apify_client import ApifyClient

ACTOR = "andronixmd/speech-to-text-transcriber"
SAMPLE = "https://storage.googleapis.com/cloud-samples-data/speech/commercial_mono.wav"

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {"urls": [sys.argv[1] if len(sys.argv) > 1 else SAMPLE], "quality": "speakers"}
if len(sys.argv) > 2:
    run_input["language"] = sys.argv[2]  # set it when you know it: detection can be wrong on short clips

run = client.actor(ACTOR).call(run_input=run_input, max_total_charge_usd=Decimal("1.00"), logger=None)

for item in client.dataset(run.default_dataset_id).iterate_items():
    if item.get("error"):
        print(f"FAILED {item.get('url')}: {item['error']}")
        continue
    for paragraph in item["paragraphs"]:
        start = int(paragraph["start_s"])
        print(f"[{start // 60:02d}:{start % 60:02d}] {paragraph.get('speaker', '?')}: {paragraph['text']}")
