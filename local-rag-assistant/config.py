"""
Merkezi Yapılandırma Modülü (Configuration)
============================================
Tüm proje ayarları tek bir yerde. Öğrenciler bu dosyayı düzenleyerek
model adı, chunk boyutu, veritabanı yolu gibi parametreleri
kolayca değiştirebilir.
"""

from pathlib import Path

# ─── Proje Dizinleri ─────────────────────────────────────────────
PROJECT_ROOT = Path(__file__).resolve().parent
DATABASE_DIR = PROJECT_ROOT / "database"
DOCS_DIR = PROJECT_ROOT / "docs"
DATABASE_PATH = DATABASE_DIR / "rag_store.db"

# ─── Foundry Local Model Adları ──────────────────────────────────
# Chat modeli: Phi-3.5 Mini (hız ve kalite dengesi iyi)
CHAT_MODEL_NAME = "phi-3.5-mini"

# Embedding modeli: sentence-transformers (tamamen yerel ve çevrimdışı)
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"

# ─── Chunk (Parçalama) Ayarları ──────────────────────────────────
# Maksimum kelime sayısı (yaklaşık token sayısı)
CHUNK_MAX_TOKENS = 200

# Parçalar arasındaki örtüşme (kelime sayısı olarak)
CHUNK_OVERLAP = 25

# ─── Retrieval (Arama) Ayarları ──────────────────────────────────
# Her sorguda kaç adet en alakalı parça getirilecek
TOP_K = 3

# Minimum benzerlik skoru eşiği (bunun altındaki sonuçlar filtrelenir)
MIN_SIMILARITY_THRESHOLD = 0.1

# ─── LLM Ayarları ───────────────────────────────────────────────
# Maksimum üretilecek token sayısı
MAX_GENERATION_TOKENS = 512

# ─── Web Sunucu Ayarları ────────────────────────────────────────
WEB_HOST = "127.0.0.1"
WEB_PORT = 3000
WEB_DEBUG = False
