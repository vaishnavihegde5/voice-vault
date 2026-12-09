import argparse
import json
from pathlib import Path
from pydub import AudioSegment, silence
import speech_recognition as sr
from privacy import redact


def chunks(audio: AudioSegment, min_silence: int):
    ranges = silence.detect_nonsilent(audio, min_silence_len=min_silence, silence_thresh=audio.dBFS - 16)
    for start, end in ranges:
        # Retain a small buffer so clipped word boundaries are less likely.
        yield start, audio[max(0, start - 250): min(len(audio), end + 250)]


def stamp(ms: int) -> str:
    return f"{ms // 60000:02d}:{(ms // 1000) % 60:02d}"


def main():
    parser = argparse.ArgumentParser(description="Privacy-aware chunked transcription")
    parser.add_argument("audio")
    parser.add_argument("--language", default="en-US")
    parser.add_argument("--min-silence", type=int, default=700)
    args = parser.parse_args()
    source = Path(args.audio)
    out = Path("output") / source.stem
    out.mkdir(parents=True, exist_ok=True)
    audio = AudioSegment.from_file(source).set_channels(1).set_frame_rate(16000)
    recognizer, rows = sr.Recognizer(), []
    for index, (start, piece) in enumerate(chunks(audio, args.min_silence), 1):
        wav = out / f"chunk_{index}.wav"
        piece.export(wav, format="wav")
        with sr.AudioFile(str(wav)) as recording:
            try:
                text = recognizer.recognize_google(recognizer.record(recording), language=args.language)
            except sr.UnknownValueError:
                text = "[Unclear audio]"
            except sr.RequestError as error:
                raise SystemExit(f"Speech service request failed: {error}")
        clean, flags = redact(text)
        rows.append({"start_ms": start, "timestamp": stamp(start), "text": text, "redacted_text": clean, "privacy_flags": flags})
        wav.unlink(missing_ok=True)
        print(f"[{stamp(start)}] {text}")
    (out / "transcript.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    (out / "transcript.md").write_text("# Transcript\n\n" + "\n\n".join(f"**[{r['timestamp']}]** {r['text']}" for r in rows), encoding="utf-8")
    (out / "transcript.redacted.md").write_text("# Redacted transcript\n\n" + "\n\n".join(f"**[{r['timestamp']}]** {r['redacted_text']}" for r in rows), encoding="utf-8")
    print(f"\nSaved {len(rows)} timestamped chunks to {out}")


if __name__ == "__main__":
    main()
