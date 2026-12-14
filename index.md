---
layout: home
title: "Speech to Text API: examples and guides"
description: "Turn audio and video into text, SRT/VTT subtitles and speaker-labelled transcripts with one API call. Runnable Python, Node.js and curl examples and short how-to guides."
---

Runnable examples and short guides for turning audio and video into text, SRT/VTT
subtitles and speaker-labelled transcripts with one API call. They use the
[Speech to Text Actor](https://apify.com/andronixmd/speech-to-text-transcriber) on Apify,
which runs Whisper large-v3 and Deepgram Nova-3 for you: there is no model to host and no
GPU to rent.

## Guides

- [Speaker diarization API: transcribe audio with speaker labels]({{ "/docs/speaker-diarization-api.html" | relative_url }})
- [Transcribe a podcast RSS feed to text]({{ "/docs/transcribe-podcast-rss-feed.html" | relative_url }})
- [Transcribe audio or video from a Google Drive or Dropbox link]({{ "/docs/transcribe-google-drive-dropbox-audio.html" | relative_url }})
- [Transcribe a local audio or video file without a public link]({{ "/docs/transcribe-local-audio-file.html" | relative_url }})

## Quick start

```bash
export APIFY_TOKEN=...   # free Apify account: Console > Settings > API & Integrations

curl -sS -X POST \
  "https://api.apify.com/v2/acts/andronixmd~speech-to-text-transcriber/run-sync-get-dataset-items?maxTotalChargeUsd=0.5&fields=url,language,duration_s,text,error" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://storage.googleapis.com/cloud-samples-data/speech/commercial_mono.wav"]}'
```

The [examples on GitHub](https://github.com/andronixmd/speech-to-text-api-examples) cover
Python, Node.js, curl, a podcast feed, a local file, subtitles, speaker labels and an n8n
workflow. They also show how to connect AI agents such as Claude Code, Codex and Cursor
through Apify's MCP server.

## Price

$0.01 per started audio minute on Apify's Free plan ($0.015 with speaker labels), plus
$0.005 once per run. A link that cannot be fetched is not charged. Apify's Free plan
includes $5 of usage each month. The
[Pricing tab](https://apify.com/andronixmd/speech-to-text-transcriber/pricing) has the
current prices.
