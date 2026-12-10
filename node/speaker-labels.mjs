// Transcribe a recording with speaker labels (who said what).
// Usage: node speaker-labels.mjs [URL] [LANGUAGE]
// Speaker labels use the speaker-label price per minute; see the Actor's Pricing tab.
import { ApifyClient } from 'apify-client';

const ACTOR = 'andronixmd/speech-to-text-transcriber';
const SAMPLE = 'https://storage.googleapis.com/cloud-samples-data/speech/commercial_mono.wav';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const [url = SAMPLE, language] = process.argv.slice(2);
// Set the language when you know it: detection can be wrong on short clips.
const input = { urls: [url], quality: 'speakers', ...(language ? { language } : {}) };

const run = await client.actor(ACTOR).call(input, { maxTotalChargeUsd: 1, log: null });

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
  if (item.error) {
    console.log(`FAILED ${item.url}: ${item.error}`);
    continue;
  }
  for (const paragraph of item.paragraphs) {
    const start = Math.floor(paragraph.start_s);
    const clock = `${String(Math.floor(start / 60)).padStart(2, '0')}:${String(start % 60).padStart(2, '0')}`;
    console.log(`[${clock}] ${paragraph.speaker ?? '?'}: ${paragraph.text}`);
  }
}
