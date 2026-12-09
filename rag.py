"""Local, citation-first RAG for Voice Vault transcripts.

It indexes redacted chunks, so a shared or searched index does not retain the
patterns Privacy Pass has removed. The `ask` command returns grounded evidence
with original timestamps instead of fabricating an answer.
"""
import argparse
import json
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"


def load_model():
    return SentenceTransformer(MODEL_NAME)


def index(transcript: Path) -> Path:
    rows = json.loads(transcript.read_text(encoding="utf-8"))
    texts = [row["redacted_text"] for row in rows if row["redacted_text"].strip()]
    rows = [row for row in rows if row["redacted_text"].strip()]
    if not texts:
        raise SystemExit("No transcript text was available to index.")
    vectors = load_model().encode(texts, normalize_embeddings=True).astype("float32")
    store = transcript.parent / "rag_index"
    store.mkdir(exist_ok=True)
    faiss.write_index(faiss.IndexFlatIP(vectors.shape[1]), str(store / "chunks.faiss"))
    # Re-open only to add vectors; this keeps the serialised index portable.
    db = faiss.read_index(str(store / "chunks.faiss"))
    db.add(vectors)
    faiss.write_index(db, str(store / "chunks.faiss"))
    (store / "chunks.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(f"Indexed {len(rows)} redacted chunks in {store}")
    return store


def ask(folder: Path, question: str, top_k: int = 4):
    store = folder / "rag_index"
    db = faiss.read_index(str(store / "chunks.faiss"))
    rows = json.loads((store / "chunks.json").read_text(encoding="utf-8"))
    query = load_model().encode([question], normalize_embeddings=True).astype("float32")
    scores, ids = db.search(query, min(top_k, len(rows)))
    print(f"Evidence for: {question}\n")
    for rank, (score, idx) in enumerate(zip(scores[0], ids[0]), 1):
        row = rows[int(idx)]
        print(f"{rank}. [{row['timestamp']}] relevance {score:.2f}\n   {row['redacted_text']}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Local citation-first transcript RAG")
    commands = parser.add_subparsers(dest="command", required=True)
    build = commands.add_parser("index")
    build.add_argument("transcript", type=Path)
    query = commands.add_parser("ask")
    query.add_argument("folder", type=Path, help="Folder containing transcript.json and rag_index/")
    query.add_argument("question")
    query.add_argument("--top-k", type=int, default=4)
    args = parser.parse_args()
    if args.command == "index":
        index(args.transcript)
    else:
        ask(args.folder, args.question, args.top_k)
