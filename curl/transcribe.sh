#!/usr/bin/env bash
# Transcribe one audio or video URL with a single HTTP request and print the text.
# Usage: APIFY_TOKEN=... ./transcribe.sh [URL]
# The request waits for the run to finish (up to 5 minutes), so use it for short recordings.
# For long ones start the run with /runs and read the dataset when it has finished.
set -euo pipefail

URL="${1:-https://storage.googleapis.com/cloud-samples-data/speech/commercial_mono.wav}"

# maxTotalChargeUsd is a spending cap for this run, not the price.
curl --silent --show-error --fail \
  --request POST \
  --header "Authorization: Bearer ${APIFY_TOKEN:?Set APIFY_TOKEN first}" \
  --header "Content-Type: application/json" \
  --data "{\"urls\": [\"${URL}\"]}" \
  "https://api.apify.com/v2/acts/andronixmd~speech-to-text-transcriber/run-sync-get-dataset-items?maxTotalChargeUsd=0.5&fields=url,language,duration_s,text,error"
echo
