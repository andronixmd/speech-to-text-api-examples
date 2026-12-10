# n8n workflow: interview recordings to Google Docs

`interview-recordings-to-google-docs.json` shows a form where you submit a public audio or
video URL. It transcribes the recording with speaker labels, a summary, chapters and action
items, and creates one Google Doc per recording.

1. In n8n, open **Workflows > Import from file** and choose the JSON file.
2. Add your Apify API token and your Google Docs credentials to the nodes that ask for them.
3. In **Set your options**, set the Google Drive folder and the spending cap.
4. Read the sticky notes in the workflow: they describe each step and what the Doc contains.

The workflow calls [Speech to Text](https://apify.com/andronixmd/speech-to-text-transcriber)
on Apify. Speaker labels, the summary, chapters and action items are priced separately from
plain transcription; see the Actor's
[Pricing tab](https://apify.com/andronixmd/speech-to-text-transcriber/pricing).
