// Transcribe one audio or video URL to text.
// Usage: node transcribe-url.mjs [URL] [LANGUAGE]
// The URL can be a direct MP3, WAV, MP4 or other media file, a Google Drive or Dropbox
// share link, or a TikTok or Instagram video page. LANGUAGE is an optional hint such as en or ro.
import { ApifyClient } from 'apify-client';

const ACTOR = 'andronixmd/speech-to-text-transcriber';
const SAMPLE = 'https://storage.googleapis.com/cloud-samples-data/speech/commercial_mono.wav';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const [url = SAMPLE, language] = process.argv.slice(2);
const input = { urls: [url], ...(language ? { language } : {}) };

// maxTotalChargeUsd is a spending cap for this run, not the price.
const run = await client.actor(ACTOR).call(input, { maxTotalChargeUsd: 0.5, log: null });

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
  if (item.error) {
    console.log(`FAILED ${item.url}: ${item.error}`);
    continue;
  }
  console.log(`${item.url} | language ${item.language} | ${item.duration_s} s | engine ${item.engine}`);
  console.log(item.text);
}
