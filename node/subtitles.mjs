// Create SRT and VTT subtitle files from audio or video URLs.
// Usage: node subtitles.mjs [URL ...]
// Writes subtitles-000.srt and subtitles-000.vtt (one pair per input URL) to the current folder.
import { writeFile } from 'node:fs/promises';
import { ApifyClient } from 'apify-client';

const ACTOR = 'andronixmd/speech-to-text-transcriber';
const SAMPLE = 'https://storage.googleapis.com/cloud-samples-data/speech/commercial_mono.wav';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const urls = process.argv.slice(2);
const input = {
  urls: urls.length ? urls : [SAMPLE],
  timestamps: 'segment', // 'word' adds word-level timing
  subtitleProfile: 'standard', // 'short' makes shorter lines for vertical video
};
const run = await client.actor(ACTOR).call(input, { maxTotalChargeUsd: 1, log: null });

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const [index, item] of items.entries()) {
  if (item.error) {
    console.log(`FAILED ${item.url}: ${item.error}`);
    continue;
  }
  for (const extension of ['srt', 'vtt']) {
    const path = `subtitles-${String(index).padStart(3, '0')}.${extension}`;
    await writeFile(path, item[extension], 'utf8');
    console.log(`saved ${path}`);
  }
}
