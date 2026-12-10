"""Transcribe an audio or video file from your computer.

Usage: python transcribe_local_file.py PATH [LANGUAGE]
The file is uploaded to a key-value store in your own Apify account, and the Actor reads it
from there. The store is unnamed, so Apify deletes it after your data-retention period.
"""
import mimetypes
import os
import sys
from decimal import Decimal
from pathlib import Path
from urllib.parse import quote

from apify_client import ApifyClient

ACTOR = "andronixmd/speech-to-text-transcriber"

if len(sys.argv) < 2:
    sys.exit("Usage: python transcribe_local_file.py PATH [LANGUAGE]")
path = Path(sys.argv[1])

client = ApifyClient(os.environ["APIFY_TOKEN"])

store = client.key_value_stores().get_or_create()
content_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
client.key_value_store(store.id).set_record(path.name, path.read_bytes(), content_type=content_type)

run_input = {
    "files": [f"https://api.apify.com/v2/key-value-stores/{store.id}/records/{quote(path.name)}"],
    # Lets the run read the store when your Apify account restricts storage access.
    "filesStore": store.id,
}
if len(sys.argv) > 2:
    run_input["language"] = sys.argv[2]

run = client.actor(ACTOR).call(run_input=run_input, max_total_charge_usd=Decimal("1.00"), logger=None)

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(f"FAILED: {item['error']}" if item.get("error") else item["text"])
