"""Build the in-browser AI search index for Tool Finder.

Runs in GitHub Actions (needs internet to download the model once).

Outputs (all under assets/ai/):
  model/meta.json      tokenizer settings and model facts
  model/vocab.json     token list, by id
  model/vectors.i8     int8 token vectors (vocab x dim)
  model/scales.f32     float32 scale per token row
  catalog.json         urls in vector order, build info
  catalog.i8           int8 catalog vectors (entries x dim)
  catalog-scales.f32   float32 scale per catalog row
And /tmp/ai-fixtures.json for the Node parity test.

Skips the rebuild when the catalog text and model have not changed (use --force to rebuild).
"""
import hashlib
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from model2vec import StaticModel

MODEL_ID = "minishlab/potion-base-8M"
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "ai"
MODEL_DIR = OUT / "model"
ENGINE_VERSION = "1"


def catalog_entries():
    page = (ROOT / "classic.html").read_text(encoding="utf-8")
    m = re.search(r'<script[^>]*id="resource-data"[^>]*>(.*?)</script>', page, re.S)
    core = json.loads(m.group(1))
    rows = json.loads((ROOT / "deep-library.json").read_text(encoding="utf-8"))
    seen, entries = set(), []

    def add(url, text):
        if not url or url in seen:
            return
        seen.add(url)
        entries.append((url, re.sub(r"\s+", " ", html.unescape(text)).strip()))

    for r in core:
        add(r.get("url"), ". ".join(x for x in [
            r.get("name", ""), r.get("description", ""), r.get("plain", ""),
            r.get("beginnerUse") or r.get("use", ""), r.get("category", "")] if x))
    for r in rows:
        add(r.get("u"), ". ".join(x for x in [
            r.get("n", ""), r.get("d", ""), r.get("e", ""), r.get("c", ""), r.get("s", "")] if x))
    return entries


def tokenizer_settings(model):
    spec = json.loads(model.tokenizer.to_str())
    norm = spec.get("normalizer") or {}
    pre = spec.get("pre_tokenizer") or {}
    tm = spec.get("model") or {}
    if norm.get("type") != "BertNormalizer" or pre.get("type") != "BertPreTokenizer" or tm.get("type") != "WordPiece":
        raise SystemExit(f"Unsupported tokenizer: normalizer={norm.get('type')} pre={pre.get('type')} model={tm.get('type')}")
    lowercase = bool(norm.get("lowercase", True))
    strip = norm.get("strip_accents")
    vocab = tm["vocab"]
    unk = tm.get("unk_token", "[UNK]")
    return {
        "lowercase": lowercase,
        "stripAccents": lowercase if strip is None else bool(strip),
        "cleanText": bool(norm.get("clean_text", True)),
        "chineseChars": bool(norm.get("handle_chinese_chars", True)),
        "prefix": tm.get("continuing_subword_prefix", "##"),
        "maxCharsPerWord": int(tm.get("max_input_chars_per_word", 100)),
        "unkId": vocab.get(unk),
    }, vocab


def effective_token_matrix(model):
    emb = np.asarray(model.embedding, dtype=np.float32)
    mapping = getattr(model, "token_mapping", None)
    weights = getattr(model, "weights", None)
    if mapping is not None:
        emb = emb[np.asarray(mapping)]
    if weights is not None:
        emb = emb * np.asarray(weights, dtype=np.float32)[:, None]
    return emb


def quantize(mat):
    peak = np.abs(mat).max(axis=1)
    scale = np.where(peak > 0, peak / 127.0, 1.0).astype(np.float32)
    q = np.clip(np.rint(mat / scale[:, None]), -127, 127).astype(np.int8)
    return q, scale


def main():
    force = "--force" in sys.argv
    entries = catalog_entries()
    digest = hashlib.sha256((MODEL_ID + ENGINE_VERSION + json.dumps(entries)).encode()).hexdigest()[:16]
    info_path = OUT / "catalog.json"
    if not force and info_path.exists():
        old = json.loads(info_path.read_text())
        if old.get("hash") == digest and (MODEL_DIR / "vectors.i8").exists():
            print("AI index already current; nothing to rebuild.")
            write_fixtures(None, None, entries)  # parity test still runs
            return

    model = StaticModel.from_pretrained(MODEL_ID)
    tok, vocab = tokenizer_settings(model)
    mat = effective_token_matrix(model)
    if mat.shape[0] < len(vocab):
        raise SystemExit(f"Matrix rows {mat.shape[0]} < vocab {len(vocab)}")
    dim = int(mat.shape[1])

    # Check that mean-of-token-vectors reproduces model2vec's own encode().
    probe = [t for _, t in entries[:200]] + ["I want to make a short video", "an AI assistant that works offline"]
    ref = np.asarray(model.encode(probe), dtype=np.float32)
    ids = model.tokenize(probe)
    mine = np.stack([mat[i[:512]].mean(axis=0) if i else np.zeros(dim, np.float32) for i in ids])
    def unit(a):
        n = np.linalg.norm(a, axis=1, keepdims=True)
        return a / np.where(n == 0, 1, n)
    agree = (unit(ref) * unit(mine)).sum(axis=1)
    print(f"model2vec parity: min cosine {agree.min():.6f}")
    if agree.min() < 0.999:
        raise SystemExit("Token-matrix reconstruction does not match model2vec encode()")

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    vocab_list = [None] * mat.shape[0]
    for token, i in vocab.items():
        vocab_list[i] = token
    q, s = quantize(mat)
    q.tofile(MODEL_DIR / "vectors.i8")
    s.tofile(MODEL_DIR / "scales.f32")
    (MODEL_DIR / "vocab.json").write_text(json.dumps(vocab_list, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (MODEL_DIR / "meta.json").write_text(json.dumps({
        "model": MODEL_ID,
        "license": "MIT (Minish Lab)",
        "dim": dim,
        "vocabSize": len(vocab_list),
        "maxTokens": 512,
        "tokenizer": tok,
    }, indent=1), encoding="utf-8")

    # Catalog vectors use the same quantized token matrix the browser uses.
    deq = q.astype(np.float32) * s[:, None]
    cat_ids = model.tokenize([t for _, t in entries])
    vecs = np.stack([deq[i[:512]].mean(axis=0) if i else np.zeros(dim, np.float32) for i in cat_ids])
    vecs = unit(vecs)
    cq, cs = quantize(vecs)
    cq.tofile(OUT / "catalog.i8")
    cs.tofile(OUT / "catalog-scales.f32")
    info_path.write_text(json.dumps({
        "hash": digest,
        "model": MODEL_ID,
        "dim": dim,
        "count": len(entries),
        "built": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "urls": [u for u, _ in entries],
    }, separators=(",", ":")), encoding="utf-8")
    print(f"Built AI index: {len(entries)} entries, {dim} dims, vocab {len(vocab_list)}")
    write_fixtures(model, deq, entries)


def write_fixtures(model, deq, entries):
    """Tokenizer and vector samples for the Node parity test."""
    if model is None:
        model = StaticModel.from_pretrained(MODEL_ID)
        mat = effective_token_matrix(model)
        q, s = quantize(mat)
        deq = q.astype(np.float32) * s[:, None]
    texts = [t for _, t in entries[::20]] + [
        "I want to make a short video", "AI that works offline on my iPhone",
        "Café résumé naïve — “smart quotes” & symbols $100 <tag> 日本語 emoji 🚀",
        "", "   ", "MCP server for GitHub issues", "turn a PDF into slides",
    ]
    ids = model.tokenize(texts)
    vecs = []
    for i in ids:
        v = deq[i[:512]].mean(axis=0) if i else None
        if v is not None:
            v = v / (np.linalg.norm(v) or 1)
        vecs.append(None if v is None else [round(float(x), 6) for x in v])
    Path("/tmp/ai-fixtures.json").write_text(json.dumps({"texts": texts, "ids": ids, "vectors": vecs}), encoding="utf-8")


if __name__ == "__main__":
    main()
