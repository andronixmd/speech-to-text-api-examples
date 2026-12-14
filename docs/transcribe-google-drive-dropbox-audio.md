---
layout: page
title: "Transcribe audio or video from a Google Drive or Dropbox link"
description: "Paste a Google Drive or Dropbox share link to an MP3, M4A or MP4 and get the transcript and subtitles, with no download step. What works, what does not, and the price."
---

**Short answer:** share the file with "Anyone with the link" and pass the share link in
`urls`. The Actor turns it into the provider's direct download link, downloads the file
and transcribes it. You do not need to change the link yourself.

```bash
export APIFY_TOKEN=...   # free Apify account: Console > Settings > API & Integrations

curl -sS -X POST \
  "https://api.apify.com/v2/acts/andronixmd~speech-to-text-transcriber/run-sync-get-dataset-items?maxTotalChargeUsd=0.5&fields=url,language,duration_s,text,error" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://drive.google.com/file/d/FILE_ID/view?usp=sharing", "https://www.dropbox.com/scl/fi/FILE/recording.m4a?rlkey=KEY&dl=0"]}'
```

Google Drive and Dropbox links can go in the same run as direct MP3 links, podcast pages,
TikTok videos and Instagram Reels. Each link becomes one result.

## What works

- A **single file** shared with "Anyone with the link", on Google Drive or Dropbox.
- Audio and video files: MP3, WAV, M4A, AAC, OGG, OPUS, FLAC, MP4, MOV, MKV, WEBM and
  other common formats, up to four hours each.

## What does not

- **Folders.** Share each file, or use a podcast feed or a list of links.
- **Large files Google Drive cannot virus-scan.** Drive shows a warning page instead of the
  file. The row then fails with a clear error and is not charged. Use a direct link, or
  [upload the file to Apify]({{ "/docs/transcribe-local-audio-file.html" | relative_url }}).
- **Private files** that need a sign-in. The Actor does not log in to any account.

## Price

$0.01 per started audio minute on Apify's Free plan, plus $0.005 once per run; $0.015 per
minute with speaker labels. A share link costs the same as a direct file, and a link that
cannot be downloaded is not charged.

[Open the Speech to Text Actor on Apify](https://apify.com/andronixmd/speech-to-text-transcriber)
