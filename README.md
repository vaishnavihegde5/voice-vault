# Voice Vault

**A dark, browser-based voice workspace for capturing and searching spoken notes.**

Voice Vault lets you start and stop live transcription from a single microphone control, save sessions to a local recording library, and search each transcript through source-cited retrieval.

## Highlights

- Single-tap start/stop transcription in supported browsers
- Dark, responsive recording workspace with animated waveform and timer
- Local recording library backed by browser storage
- Draft saving and deletion
- Citation-first retrieval that surfaces the most relevant transcript moments

## Quick start

```bash
npm install
npm run dev
```

Live transcription uses the browser Web Speech API, which is best supported in Chrome. You can always paste and edit a transcript manually.

## Output

Saved sessions remain in the browser's local storage and can be reopened through the top-right Library.

## Retrieval

“Ask the Transcript” performs local, citation-first keyword retrieval: it ranks transcript lines against your question and shows the best source moments. This makes every answer reviewable rather than inventing unsupported claims.

## License

MIT