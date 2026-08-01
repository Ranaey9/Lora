"""
LORA – Flask Web Sunucusu
=========================
REST API ve web arayüzünü sunar. Tamamen çevrimdışı çalışır.

Uç noktalar:
    GET  /            – Web arayüzü (index.html)
    POST /api/chat    – Soru-cevap API'si
    GET  /api/status  – Sistem durumu
    POST /api/upload  – Çalışma sırasında belge yükleme
"""

import json
import os
import traceback
from pathlib import Path

from flask import Flask, request, jsonify, render_template

from config import (
    DATABASE_PATH, DOCS_DIR, DATABASE_DIR,
    WEB_HOST, WEB_PORT, WEB_DEBUG,
    TOP_K,
)


def create_app() -> Flask:
    """Flask uygulamasını oluşturur ve yapılandırır."""

    app = Flask(
        __name__,
        template_folder=str(Path(__file__).parent / "templates"),
        static_folder=str(Path(__file__).parent / "static"),
    )
    app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024  # 16 MB upload limit

    # ─── Ana Sayfa ───────────────────────────────────────────────

    @app.route("/")
    def index():
        """Premium web arayüzünü sunar."""
        return render_template("index.html")

    # ─── Sohbet API'si ───────────────────────────────────────────

    @app.route("/api/chat", methods=["POST"])
    def chat():
        """Kullanıcı sorusuna RAG tabanlı yanıt üretir.

        Request JSON:
            {"query": "Python nedir?", "top_k": 3}

        Response JSON:
            {
              "answer": "...",
              "sources": [...],
              "chunk_count": 42,
              "status": "ok"
            }
        """
        try:
            data = request.get_json(force=True)
            query = data.get("query", "").strip()

            if not query:
                return jsonify({"status": "error", "message": "Soru boş olamaz."}), 400

            top_k = data.get("top_k", TOP_K)

            # Lazy import – ilk istek biraz yavaş olabilir (model yükleme)
            from retrieval import get_top_chunks, get_chunk_count
            from llm import answer_query

            db_path = str(DATABASE_PATH)

            if not DATABASE_PATH.exists():
                return jsonify({
                    "status": "error",
                    "message": "Veritabanı bulunamadı. Önce 'python main.py ingest' çalıştırın.",
                }), 503

            # 1. Alakalı parçaları bul
            chunks = get_top_chunks(db_path, query, top_k=top_k)

            # 2. LLM ile yanıt üret
            result = answer_query(query, chunks)

            return jsonify({
                "status": "ok",
                "answer": result["answer"],
                "sources": result["sources"],
                "chunk_count": get_chunk_count(DATABASE_PATH),
            })

        except RuntimeError as e:
            traceback.print_exc()
            err_msg = str(e)
            if "Foundry" in err_msg or "service" in err_msg.lower():
                return jsonify({
                    "status": "error",
                    "message": f"Foundry servisi hatası: {err_msg}",
                    "hint": "Terminalde 'foundry service start' komutunu çalıştırın.",
                }), 503
            return jsonify({
                "status": "error",
                "message": f"Sunucu hatası: {err_msg}",
            }), 500
        except Exception as e:
            traceback.print_exc()
            return jsonify({
                "status": "error",
                "message": f"Sunucu hatası: {str(e)}",
            }), 500

    # ─── Durum API'si ────────────────────────────────────────────

    @app.route("/api/status", methods=["GET"])
    def status():
        """Sistem durumunu döndürür."""
        try:
            from retrieval import get_chunk_count

            db_exists = DATABASE_PATH.exists()
            chunk_count = get_chunk_count(DATABASE_PATH) if db_exists else 0

            # Belge sayısını hesapla
            doc_count = 0
            if DOCS_DIR.exists():
                doc_count = len(
                    list(DOCS_DIR.rglob("*.md")) + list(DOCS_DIR.rglob("*.txt"))
                )

            # SDK ve model durumu
            sdk_available = False
            try:
                from foundry_local import FoundryLocalManager
                sdk_available = True
            except ImportError:
                pass

            # Aktif cihaz bilgisi (model yüklendiyse)
            active_device = None
            try:
                from llm import _active_device
                active_device = _active_device
            except (ImportError, AttributeError):
                pass

            return jsonify({
                "status": "ok",
                "database_exists": db_exists,
                "chunk_count": chunk_count,
                "document_count": doc_count,
                "sdk_available": sdk_available,
                "active_device": active_device,
                "db_size_kb": round(
                    DATABASE_PATH.stat().st_size / 1024, 1
                ) if db_exists else 0,
            })
        except Exception as e:
            return jsonify({"status": "error", "message": str(e)}), 500

    # ─── Belge Yükleme API'si ────────────────────────────────────

    @app.route("/api/upload", methods=["POST"])
    def upload_document():
        """Çalışma sırasında yeni belge yükler ve işler."""
        try:
            if "file" not in request.files:
                return jsonify({
                    "status": "error",
                    "message": "Dosya bulunamadı.",
                }), 400

            file = request.files["file"]
            if not file.filename:
                return jsonify({
                    "status": "error",
                    "message": "Dosya adı boş.",
                }), 400

            # Sadece .txt ve .md dosyaları kabul et
            ext = Path(file.filename).suffix.lower()
            if ext not in {".txt", ".md"}:
                return jsonify({
                    "status": "error",
                    "message": "Sadece .txt ve .md dosyaları yüklenebilir.",
                }), 400

            # Dosyayı docs/ klasörüne kaydet
            DOCS_DIR.mkdir(parents=True, exist_ok=True)
            save_path = DOCS_DIR / file.filename
            file.save(str(save_path))

            # Dosyayı işle ve veritabanına ekle
            from ingestion import ingest_single_file, initialize_database

            initialize_database(DATABASE_PATH)
            count = ingest_single_file(save_path, DATABASE_PATH)

            return jsonify({
                "status": "ok",
                "message": f"'{file.filename}' başarıyla yüklendi ve {count} parça eklendi.",
                "filename": file.filename,
                "chunks_added": count,
            })

        except Exception as e:
            traceback.print_exc()
            return jsonify({
                "status": "error",
                "message": f"Yükleme hatası: {str(e)}",
            }), 500

    return app


# ─── Doğrudan Çalıştırma ────────────────────────────────────────

if __name__ == "__main__":
    app = create_app()
    print(f"\n🌐 LORA Web Arayüzü: http://{WEB_HOST}:{WEB_PORT}\n")
    app.run(host=WEB_HOST, port=WEB_PORT, debug=WEB_DEBUG)
