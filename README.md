# Speech to text API examples: Python, Node.js and curl

Runnable examples that turn audio and video into text, SRT/VTT subtitles and
speaker-labelled transcripts through one API call. They use the
[Speech to Text Actor](https://apify.com/andronixmd/speech-to-text-transcriber) on Apify,
which runs Whisper large-v3 and Deepgram Nova-3 for you: there is no model to host and no GPU
to rent.

What you can send:

- a direct link to an MP3, WAV, M4A, MP4, MOV, WEBM or other media file
- a Google Drive or Dropbox share link to one file
- a TikTok video or Instagram Reel link
- a podcast RSS feed
- a file from your computer

## Examples

| Task | Python | Node.js |
|---|---|---|
| Transcribe a URL to text | [`transcribe_url.py`](python/transcribe_url.py) | [`transcribe-url.mjs`](node/transcribe-url.mjs) |
| Create SRT and VTT subtitles | [`subtitles.py`](python/subtitles.py) | [`subtitles.mjs`](node/subtitles.mjs) |
| Speaker labels (who said what) | [`speaker_labels.py`](python/speaker_labels.py) | [`speaker-labels.mjs`](node/speaker-labels.mjs) |
| Transcribe a local file | [`transcribe_local_file.py`](python/transcribe_local_file.py) | [`transcribe-local-file.mjs`](node/transcribe-local-file.mjs) |
| Transcribe the newest episodes of a podcast feed | [`podcast_feed.py`](python/podcast_feed.py) | |
| One HTTP request, no client library | [`curl/transcribe.sh`](curl/transcribe.sh) | |
| n8n workflow: interview recording to Google Doc | [`n8n/`](n8n/) | |

Without an argument, the URL examples transcribe a public 45-second sample recording, so
you can run them as they are.

## Guides

Short how-to pages, also on the [project site](https://andronixmd.github.io/speech-to-text-api-examples/):

- [Speaker diarization API: transcribe audio with speaker labels](docs/speaker-diarization-api.md)
- [Transcribe a podcast RSS feed to text](docs/transcribe-podcast-rss-feed.md)
- [Transcribe audio or video from a Google Drive or Dropbox link](docs/transcribe-google-drive-dropbox-audio.md)
- [Transcribe a local audio or video file without a public link](docs/transcribe-local-audio-file.md)

## Quick start

1. Create a free [Apify account](https://console.apify.com/sign-up). The Free plan includes
   $5 of usage each month ([Apify pricing](https://apify.com/pricing)).
2. Copy your API token from **Settings > API & Integrations** in Apify Console and set it:

   ```bash
   export APIFY_TOKEN=your_token
   ```

### Python (3.11 or newer)

```bash
cd python
pip install -r requirements.txt
python transcribe_url.py
python transcribe_url.py https://example.com/interview.mp3 en
```

### Node.js (20 or newer)

```bash
cd node
npm install
node transcribe-url.mjs
node subtitles.mjs https://example.com/talk.mp4
```

### curl

```bash
./curl/transcribe.sh https://example.com/voice-note.m4a
```

## The call in short

```python
from apify_client import ApifyClient

client = ApifyClient("your_token")
run = client.actor("andronixmd/speech-to-text-transcriber").call(
    run_input={"urls": ["https://example.com/interview.mp3"], "language": "en"}
)
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item["text"])
```

## Use it from AI agents (MCP)

Apify's MCP server turns the Actor into a tool that Claude, Codex, Cursor, ChatGPT and
other MCP clients can call. The `tools` parameter limits the server to this Actor:

```text
https://mcp.apify.com/?tools=andronixmd/speech-to-text-transcriber
```

Each call starts a paid run, so ask the agent to set a spending cap
(`maxTotalChargeUsd`) and to keep the list of links short. Most clients sign in to Apify
with OAuth in the browser. Where a client takes a header instead, send your token as
`Authorization: Bearer <APIFY_TOKEN>`.

**Claude Code**

```bash
claude mcp add --transport http apify "https://mcp.apify.com/?tools=andronixmd/speech-to-text-transcriber"
# or with a token instead of OAuth:
claude mcp add --transport http apify "https://mcp.apify.com/?tools=andronixmd/speech-to-text-transcriber" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

**OpenAI Codex** (`~/.codex/config.toml`)

```toml
[mcp_servers.apify]
url = "https://mcp.apify.com/?tools=andronixmd/speech-to-text-transcriber"
bearer_token_env_var = "APIFY_TOKEN"
```

Without the `bearer_token_env_var` line, run `codex mcp login apify` to sign in with OAuth.

**Cursor** (`.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "apify": {
      "type": "http",
      "url": "https://mcp.apify.com/?tools=andronixmd/speech-to-text-transcriber",
      "headers": { "Authorization": "Bearer ${env:APIFY_TOKEN}" }
    }
  }
}
```

**VS Code with GitHub Copilot** (`.mcp.json` in the workspace root; you sign in with OAuth)

```json
{
  "mcpServers": {
    "apify": {
      "type": "http",
      "url": "https://mcp.apify.com/?tools=andronixmd/speech-to-text-transcriber"
    }
  }
}
```

**Gemini CLI**

```bash
gemini mcp add --transport http apify "https://mcp.apify.com/?tools=andronixmd/speech-to-text-transcriber" \
  -H "Authorization: Bearer $APIFY_TOKEN"
```

**Claude (claude.ai and Claude Desktop) and ChatGPT:** add a custom connector (in
ChatGPT, a custom MCP server) with the URL above and sign in with OAuth. To change the
tools later, remove the connector and add it again.

[Apify's MCP documentation](https://docs.apify.com/mcp) has the
current setup for each client.

## Input fields used here

| Field | Meaning |
|---|---|
| `urls` | List of audio or video links. |
| `files` and `filesStore` | Link to a file you uploaded to an Apify key-value store, and that store's ID. See the local-file examples. |
| `feedUrls`, `maxItemsPerSource` | Podcast feeds and how many of the newest episodes to take from each. |
| `language` | Optional hint such as `en`, `ro` or `pt-BR`. Set it when you know the language: automatic detection can be wrong on very short clips. |
| `quality` | `fast`, `accurate` (default) or `speakers` for speaker labels. |
| `timestamps` | `segment` (default), `word` or `none`. |
| `subtitleProfile` | `standard` or `short` subtitle lines. |

The Actor has more options, including summaries, chapters, translation and passages for
RAG. The [Actor page](https://apify.com/andronixmd/speech-to-text-transcriber) lists them
all.

## Output

Each input becomes one dataset item. [`sample-output/result.json`](sample-output/result.json)
is the unedited result of `transcribe_url.py` on the sample recording.

| Field | Content |
|---|---|
| `text` | The full transcript. |
| `language`, `duration_s`, `engine` | Detected or given language, length in seconds, and the engine that transcribed it. |
| `segments` | Timed pieces: `t0`, `t1` (seconds) and `text`. |
| `paragraphs` | Readable blocks with `start_s`, `end_s`, `text` and, with speaker labels, `speaker`. |
| `srt`, `vtt` | Ready subtitle files as strings. |
| `error` | Present instead of `text` when a link failed. Always check it first. |

A very long recording can return `result_record_key` in place of inline text: read that key
from the run's key-value store, as the Actor's README describes.

## Price

Prices on Apify's Free plan on 10 December 2026; the Actor's
[Pricing tab](https://apify.com/andronixmd/speech-to-text-transcriber/pricing) has the
current ones.

- $0.005 once per run
- $0.01 per started audio minute
- $0.015 per started audio minute with speaker labels
- a link that cannot be fetched is not charged

Each recording is rounded up to a whole minute, so 100 ten-second clips cost 100 minutes.
The examples pass a spending cap (`max_total_charge_usd` / `maxTotalChargeUsd`); raise it
for long recordings.

## YouTube

YouTube can block downloads from this Actor. For YouTube videos use
[YouTube Transcript](https://apify.com/andronixmd/youtube-transcript), which returns the
video's caption track and falls back to speech-to-text when there is none.

## License

MIT. See [LICENSE](LICENSE).
