# Voice Vault

> A dark, local-first workspace for capturing, organizing, and querying spoken notes.

**Live demo:** [voice-vault-lyart.vercel.app](https://voice-vault-lyart.vercel.app/) · **Deployment:** Vercel · **Runtime:** Next.js

## Overview

Voice Vault turns supported-browser speech recognition into editable transcript sessions. Users start or stop transcription from the microphone control, save or delete sessions, revisit them in a local Library, and query transcript content through citation-first retrieval.

## Key features

- Single-control start and stop transcription
- Dark responsive recording workspace with timer and recording state
- Editable transcripts with save and delete actions
- Local Library backed by browser storage
- Source-oriented “Ask the Transcript” retrieval
- No account, database, or server-side transcript storage in the current web app

## Architecture and retrieval model

```text
┌────────────┐ → ┌────────────┐ → ┌─────────┐ → ┌───────────┐
│ Microphone │   │ Transcript │   │ Library │   │ Ask + cites │
└────────────┘   └────────────┘   └─────────┘   └───────────┘
```

The deployed web app contains no trained ML model. Its RAG-inspired retrieval splits transcript content into source moments, ranks them against question terms, and returns the best supporting evidence. `rag.py` is a separate learning reference.

## Workflow

1. Select the microphone to start speech recognition in a supported browser.
2. Stop it to finalize the editable transcript.
3. Save the session to the local Library or delete the draft.
4. Ask a question; Voice Vault ranks relevant source snippets.

## Evaluation and insights

There is no fixed accuracy metric: transcription quality comes from the browser’s speech-recognition implementation and varies by browser, language, microphone, and environment. Retrieval is source-cited to favor reviewable evidence over unsupported answers. Chrome generally offers the strongest Web Speech API support.

## Tech stack

Next.js 15 · React 19 · Web Speech API · localStorage · Lucide React · Vercel

## Repository structure

```text
app/                 # Next.js interface and local retrieval UI
rag.py               # Python retrieval learning reference
transcribe.py        # Python transcription learning reference
privacy.py           # Python privacy utility reference
```

## Installation and setup

```bash
git clone https://github.com/vaishnavihegde5/voice-vault.git
cd voice-vault
npm install
npm run dev
```

Open `http://localhost:3000`. Build with `npm run build`, then run `npm start`.

## Inference API reference

The deployed app has no server inference API; it uses browser APIs and client functions.

| Client capability | Input | Output |
| --- | --- | --- |
| Web Speech API | Microphone audio | Interim and final transcript text |
| Session save | Title and transcript | Local Library record |
| Ask the Transcript | Question and saved text | Ranked source snippets |

## Docker deployment

```bash
docker build -t voice-vault .
docker run --rm -p 3000:3000 voice-vault
```

Open `http://localhost:3000`. Visitors must grant microphone permission and browser support may vary.

## License

Licensed under the [MIT License](LICENSE).
