"""
Arama / Geri Getirme Modülü (Retrieval)
========================================
Kullanıcı sorgusunu vektöre dönüştürür, SQLite veritabanındaki
belge vektörleriyle kosinüs benzerliği hesaplar ve en alakalı
parçaları döndürür.

Kullanım (test):
    python retrieval.py database/rag_store.db "Python nedir?"
"""

import sqlite3
import json
import math
from pathlib import Path
from typing import List, Dict

from config import (
    EMBEDDING_MODEL_NAME,
    TOP_K, MIN_SIMILARITY_THRESHOLD,
    DATABASE_PATH,
)


# ─── Matematiksel Yardımcılar (saf Python) ──────────────────────

def _dot(a: List[float], b: List[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def _norm(a: List[float]) -> float:
    return math.sqrt(sum(x * x for x in a))


def cosine_similarity(a: List[float], b: List[float]) -> float:
    """İki vektör arasındaki kosinüs benzerliğini hesaplar (-1 ↔ 1)."""
    norm_a = _norm(a)
    norm_b = _norm(b)
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return _dot(a, b) / (norm_a * norm_b)


# ─── Veritabanından Parçaları Yükleme ───────────────────────────

def load_all_chunks(db_path: Path) -> List[dict]:
    """Veritabanındaki tüm parçaları ve vektörlerini döndürür."""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT id, source, title, category, chunk, embedding FROM chunks")
    rows = cur.fetchall()
    conn.close()

    return [
        {
            "id": row[0],
            "source": row[1],
            "title": row[2],
            "category": row[3],
            "chunk": row[4],
            "embedding": json.loads(row[5]),
        }
        for row in rows
    ]


def get_chunk_count(db_path: Path) -> int:
    """Veritabanındaki toplam parça sayısını döndürür."""
    if not db_path.exists():
        return 0
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM chunks")
    count = cur.fetchone()[0]
    conn.close()
    return count


# ─── Sorgu Vektörleştirme ────────────────────────────────────────

_embedding_model = None


def _get_embedding_model():
    """Embedding modelini singleton olarak başlatır."""
    global _embedding_model
    if _embedding_model is not None:
        return _embedding_model

    from sentence_transformers import SentenceTransformer
    _embedding_model = SentenceTransformer(EMBEDDING_MODEL_NAME)
    return _embedding_model


def embed_query(query: str) -> List[float]:
    """Sorguyu anlamsal vektöre dönüştürür."""
    model = _get_embedding_model()
    embedding = model.encode([query])
    return embedding[0].tolist()


# ─── Ana Arama Fonksiyonu ────────────────────────────────────────

def get_top_chunks(
    db_path: str,
    query: str,
    top_k: int = TOP_K,
    min_score: float = MIN_SIMILARITY_THRESHOLD,
) -> List[Dict]:
    """Verilen sorgu için en alakalı *top_k* belge parçasını döndürür."""
    db = Path(db_path)
    if not db.exists():
        print(f"[!] Veritabanı bulunamadı: {db}")
        return []

    all_chunks = load_all_chunks(db)
    if not all_chunks:
        return []

    query_vec = embed_query(query)

    scored = []
    for item in all_chunks:
        sim = cosine_similarity(query_vec, item["embedding"])
        if sim >= min_score:
            scored.append({
                "source": item["source"],
                "title": item["title"],
                "category": item["category"],
                "chunk": item["chunk"],
                "similarity": round(sim, 4),
            })

    scored.sort(key=lambda x: x["similarity"], reverse=True)
    return scored[:top_k]


# ─── CLI Test Giriş Noktası ─────────────────────────────────────

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="LORA – Sorgu ile belge araması (Retrieval Test)"
    )
    parser.add_argument(
        "db", nargs="?", type=str, default=str(DATABASE_PATH),
        help=f"SQLite veritabanı yolu (varsayılan: {DATABASE_PATH})",
    )
    parser.add_argument(
        "query", type=str,
        help='Arama sorgusu (örnek: "Python nedir?")',
    )
    parser.add_argument(
        "--top-k", type=int, default=TOP_K,
        help=f"Getirilecek parça sayısı (varsayılan: {TOP_K})",
    )
    args = parser.parse_args()

    results = get_top_chunks(args.db, args.query, top_k=args.top_k)
    if not results:
        print("Sonuç bulunamadı.")
    else:
        for i, r in enumerate(results, 1):
            print(f"\n── Sonuç {i} (benzerlik: {r['similarity']:.4f}) ──")
            print(f"Kaynak: {r['source']}  |  Başlık: {r['title']}")
            print(r["chunk"][:300])
