// Transcribe an audio or video file from your computer.
// Usage: node transcribe-local-file.mjs PATH [LANGUAGE]
// The file is uploaded to a key-value store in your own Apify account, and the Actor reads it
// from there. The store is unnamed, so Apify deletes it after your data-retention period.
import { readFile } from 'node:fs/promises';
import { basename, extname } from 'node:path';
import { ApifyClient } from 'apify-client';

const ACTOR = 'andronixmd/speech-to-text-transcriber';
const CONTENT_TYPES = {
  '.mp3': 'audio/mpeg', '.wav': 'audio/wav', '.m4a': 'audio/mp4', '.ogg': 'audio/ogg', '.flac': 'audio/flac',
  '.mp4': 'video/mp4', '.mov': 'video/quicktime', '.webm': 'video/webm', '.mkv': 'video/x-matroska',
};

const [path, language] = process.argv.slice(2);
if (!path) {
  console.error('Usage: node transcribe-local-file.mjs PATH [LANGUAGE]');
  process.exit(1);
}

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const store = await client.keyValueStores().getOrCreate();
const key = basename(path);
await client.keyValueStore(store.id).setRecord({
  key,
  value: await readFile(path),
  contentType: CONTENT_TYPES[extname(path).toLowerCase()] ?? 'application/octet-stream',
});

const input = {
  files: [`https://api.apify.com/v2/key-value-stores/${store.id}/records/${encodeURIComponent(key)}`],
  // Lets the run read the store when your Apify account restricts storage access.
  filesStore: store.id,
  ...(language ? { language } : {}),
};
const run = await client.actor(ACTOR).call(input, { maxTotalChargeUsd: 1, log: null });

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) console.log(item.error ? `FAILED: ${item.error}` : item.text);
