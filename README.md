# Voice Vault

**A privacy-aware speech-to-text tool that turns recordings into searchable, timestamped notes.**

Voice Vault transcribes WAV/AIFF/FLAC audio with `SpeechRecognition`, then creates a review-ready transcript. Its distinctive feature is **Privacy Pass**: it flags likely phone numbers, email addresses, and payment-card-like sequences before you share the transcript.

## Highlights

- Simple command-line transcription workflow
- Chunk-level timestamps using silence-aware segmentation
- Privacy Pass: locally flags common sensitive-text patterns
- Exports Markdown, JSON, and a redacted shareable Markdown copy
- **Transcript RAG:** semantic search over the redacted transcript with timestamped evidence

## Quick start

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python transcribe.py recordings/interview.wav --language en-IN
python rag.py index output/interview/transcript.json
python rag.py ask output/interview "What did they decide about the deadline?"
```

For MP3/M4A input, install [FFmpeg](https://ffmpeg.org/) so pydub can convert it. Google Web Speech is used as the recognizer; audio is sent to that service during transcription. Review the service terms before processing sensitive recordings.

## Output

Each run writes a folder under `output/` containing:

- `transcript.md` — readable timestamped notes
- `transcript.json` — structured chunk data
- `transcript.redacted.md` — safer copy with Privacy Pass redactions
- `rag_index/` — optional local semantic index over redacted chunks

## Transcript RAG

The RAG workflow embeds the **redacted** transcript locally with the compact
`all-MiniLM-L6-v2` model, retrieves the most relevant timestamped chunks, and
returns those sources alongside the answer context. It deliberately does not
invent a generative answer without an LLM; this keeps the default workflow
private, auditable, and useful even offline after the model download. You can
pass the displayed evidence to an LLM of your choice when you want a natural
language synthesis.

## License

MIT
