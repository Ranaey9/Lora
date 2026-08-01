"""
Veri İşleme ve Vektörleştirme Modülü (Ingestion Pipeline)
==========================================================
Belgeleri okur, parçalara ayırır, embedding vektörlerine dönüştürür
ve SQLite veritabanına kaydeder.

Kullanım:
    python ingestion.py [docs_klasörü] [veritabanı_yolu]
"""

import sqlite3
import json
import re
import sys
from pathlib import Path
from typing import List, Tuple

from config import (
    EMBEDDING_MODEL_NAME,
    CHUNK_MAX_TOKENS, CHUNK_OVERLAP,
    DATABASE_PATH, DOCS_DIR, DATABASE_DIR,
)


# ─── Veritabanı Kurulumu ────────────────────────────────────────

def initialize_database(db_path: Path) -> None:
    """SQLite veritabanını ve gerekli tabloyu oluşturur."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS chunks (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            source    TEXT NOT NULL,
            title     TEXT DEFAULT '',
            category  TEXT DEFAULT '',
            chunk     TEXT NOT NULL,
            embedding TEXT NOT NULL
        );
        """
    )
    conn.commit()
    conn.close()
    print(f"[✓] Veritabanı hazır: {db_path}")


# ─── YAML Front-Matter Ayrıştırma ───────────────────────────────

def parse_front_matter(text: str) -> Tuple[dict, str]:
    """Markdown dosyasından YAML front-matter bilgisini ayıklar."""
    pattern = r"^---\s*\n(.*?)\n---\s*\n"
    match = re.match(pattern, text, re.DOTALL)
    if not match:
        return {}, text

    meta_block = match.group(1)
    body = text[match.end():]
    metadata = {}
    for line in meta_block.strip().split("\n"):
        if ":" in line:
            key, val = line.split(":", 1)
            metadata[key.strip()] = val.strip()
    return metadata, body


# ─── Belge Okuma ─────────────────────────────────────────────────

def load_documents(folder: Path) -> List[dict]:
    """Klasördeki tüm .txt ve .md dosyalarını okur."""
    docs = []
    for file_path in sorted(folder.rglob("*.*")):
        if file_path.suffix.lower() not in {".txt", ".md"}:
            continue
        with open(file_path, "r", encoding="utf-8") as f:
            raw = f.read()

        metadata, body = parse_front_matter(raw)
        docs.append({
            "source": str(file_path.relative_to(folder)),
            "title": metadata.get("title", file_path.stem),
            "category": metadata.get("category", ""),
            "text": body.strip(),
        })
    return docs


# ─── Metin Parçalama (Chunking) ─────────────────────────────────

def chunk_text(
    text: str,
    max_tokens: int = CHUNK_MAX_TOKENS,
    overlap: int = CHUNK_OVERLAP,
) -> List[str]:
    """Metni örtüşmeli parçalara böler."""
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    all_words: List[str] = []
    for para in paragraphs:
        all_words.extend(para.split())

    chunks: List[str] = []
    start = 0
    while start < len(all_words):
        end = min(start + max_tokens, len(all_words))
        chunk = " ".join(all_words[start:end])
        if chunk.strip():
            chunks.append(chunk)
        if end >= len(all_words):
            break
        start = end - overlap

    return chunks if chunks else [text.strip()]


# ─── Embedding Üretimi ───────────────────────────────────────────

class EmbeddingEngine:
    """Tamamen yerel sentence-transformers ile embedding vektörleri üretir."""

    def __init__(self, model_name: str = EMBEDDING_MODEL_NAME):
        self.model_name = model_name
        self._model = None

    def _ensure_ready(self):
        if self._model is not None:
            return

        print(f"[⟳] Sentence-Transformers başlatılıyor ({self.model_name})...")
        from sentence_transformers import SentenceTransformer
        
        self._model = SentenceTransformer(self.model_name)
        print(f"[✓] Embedding modeli hazır: {self.model_name}")

    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        """Metin listesini vektör listesine dönüştürür."""
        self._ensure_ready()
        embeddings = self._model.encode(texts)
        return embeddings.tolist()

    def embed_single(self, text: str) -> List[float]:
        """Tek bir metni vektöre dönüştürür."""
        return self.embed_texts([text])[0]


# ─── Veritabanına Kayıt ─────────────────────────────────────────

def store_chunks(
    db_path: Path,
    source: str,
    title: str,
    category: str,
    chunks: List[str],
    embeddings_list: List[List[float]],
) -> int:
    """Parçaları ve vektörlerini SQLite veritabanına yazar."""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    for chunk, emb in zip(chunks, embeddings_list):
        cur.execute(
            "INSERT INTO chunks (source, title, category, chunk, embedding) VALUES (?, ?, ?, ?, ?)",
            (source, title, category, chunk, json.dumps(emb)),
        )
    conn.commit()
    count = len(chunks)
    conn.close()
    return count


# ─── Ana İşleme Hattı (Pipeline) ────────────────────────────────

def ingest_folder(
    source_folder: Path,
    db_path: Path,
    reset: bool = True,
) -> int:
    """Klasördeki tüm belgeleri işleyerek veritabanına yazar."""
    print("=" * 60)
    print("   LORA – Veri İşleme Boru Hattı (Ingestion Pipeline)")
    print("=" * 60)

    if reset and db_path.exists():
        db_path.unlink()
        print("[⟳] Eski veritabanı silindi, yeniden oluşturuluyor.")
    initialize_database(db_path)

    print(f"\n[1/3] Belgeler okunuyor: {source_folder}")
    docs = load_documents(source_folder)
    if not docs:
        print("[!] Hiç belge bulunamadı. Lütfen docs/ klasörüne .txt/.md dosyaları ekleyin.")
        return 0
    print(f"      → {len(docs)} belge bulundu.")

    engine = EmbeddingEngine()
    total_chunks = 0

    print(f"\n[2/3] Belgeler parçalanıyor ve vektörleştiriliyor...")
    for i, doc in enumerate(docs, 1):
        chunks = chunk_text(doc["text"])
        print(f"      [{i}/{len(docs)}] {doc['source']} → {len(chunks)} parça")

        embs = engine.embed_texts(chunks)
        count = store_chunks(
            db_path, doc["source"], doc["title"], doc["category"],
            chunks, embs,
        )
        total_chunks += count

    print(f"\n[3/3] Tamamlandı!")
    print("-" * 60)
    print(f"[✓] Toplam {total_chunks} parça → {db_path}")
    print("=" * 60)
    return total_chunks


# ─── Tek Dosya Ekleme (Runtime Upload) ──────────────────────────

def ingest_single_file(file_path: Path, db_path: Path) -> int:
    """Çalışma sırasında tek bir dosyayı veritabanına ekler."""
    initialize_database(db_path)

    with open(file_path, "r", encoding="utf-8") as f:
        raw = f.read()

    metadata, body = parse_front_matter(raw)
    source = file_path.name
    title = metadata.get("title", file_path.stem)
    category = metadata.get("category", "")

    chunks = chunk_text(body.strip())
    engine = EmbeddingEngine()
    embs = engine.embed_texts(chunks)
    count = store_chunks(db_path, source, title, category, chunks, embs)
    print(f"[✓] {source}: {count} parça eklendi.")
    return count


# ─── CLI Giriş Noktası ──────────────────────────────────────────

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="LORA – Belge İşleme Boru Hattı (Ingestion Pipeline)"
    )
    parser.add_argument(
        "folder", nargs="?", type=str, default=str(DOCS_DIR),
        help=f"Belgelerin bulunduğu klasör (varsayılan: {DOCS_DIR})",
    )
    parser.add_argument(
        "db", nargs="?", type=str, default=str(DATABASE_PATH),
        help=f"SQLite veritabanı yolu (varsayılan: {DATABASE_PATH})",
    )
    parser.add_argument(
        "--no-reset", action="store_true",
        help="Mevcut veritabanını silmeden yeni belgeler ekle",
    )
    args = parser.parse_args()

    ingest_folder(
        Path(args.folder),
        Path(args.db),
        reset=not args.no_reset,
    )
