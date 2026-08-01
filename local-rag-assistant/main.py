"""
LORA – Ana Giriş Noktası (Main Entry Point)
============================================
CLI arayüzü, belge işleme ve web sunucusu başlatma
için birleşik komut merkezi.

Kullanım:
    python main.py ingest              # Belgeleri işle
    python main.py chat                # CLI sohbet modu
    python main.py serve               # Web sunucusunu başlat
    python main.py status              # Sistem durumunu göster
"""

import argparse
import sys
from pathlib import Path

from config import DATABASE_PATH, DOCS_DIR, WEB_HOST, WEB_PORT


def cmd_ingest(args):
    """Belgeleri işleyerek veritabanına yazar."""
    from ingestion import ingest_folder

    folder = Path(args.folder) if args.folder else DOCS_DIR
    db = Path(args.db) if args.db else DATABASE_PATH
    ingest_folder(folder, db, reset=not args.no_reset)


def cmd_chat(args):
    """İnteraktif CLI sohbet modu."""
    from retrieval import get_top_chunks
    from llm import answer_query

    db = args.db or str(DATABASE_PATH)
    db_path = Path(db)

    if not db_path.exists():
        print("[!] Veritabanı bulunamadı. Önce 'python main.py ingest' çalıştırın.")
        sys.exit(1)

    print()
    print("╔══════════════════════════════════════════════╗")
    print("║      LORA – Yerel RAG Asistanı (CLI)        ║")
    print("║  Çıkmak için 'exit' veya 'quit' yazın       ║")
    print("╚══════════════════════════════════════════════╝")
    print()

    while True:
        try:
            query = input("📝 Soru: ")
        except (EOFError, KeyboardInterrupt):
            print("\n\n[Çıkılıyor...]")
            break

        query = query.strip()
        if not query:
            print("  → Lütfen bir soru girin.\n")
            continue
        if query.lower() in {"exit", "quit", "çıkış", "q"}:
            print("[Görüşürüz! 👋]")
            break

        # Alakalı parçaları bul
        print("  🔍 Belgeler aranıyor...")
        chunks = get_top_chunks(db, query, top_k=3)

        if not chunks:
            print("  ⚠ Alakalı belge bulunamadı.\n")
            continue

        # LLM ile yanıt üret
        print("  🤖 Yanıt oluşturuluyor...\n")
        result = answer_query(query, chunks)

        # Yanıtı göster
        print("─" * 50)
        print(f"💬 {result['answer']}")
        print("─" * 50)

        # Kaynakları göster
        if result["sources"]:
            print("📚 Kaynaklar:")
            for s in result["sources"]:
                sim_pct = f"{s['similarity'] * 100:.0f}%" if s["similarity"] else "?"
                print(f"   • [{sim_pct}] {s['title'] or s['source']}")
        print()


def cmd_serve(args):
    """Flask web sunucusunu başlatır."""
    from app import create_app

    host = args.host or WEB_HOST
    port = args.port or WEB_PORT

    app = create_app()
    print(f"\n🌐 LORA Web Arayüzü: http://{host}:{port}\n")
    app.run(host=host, port=port, debug=args.debug)


def cmd_status(args):
    """Sistem durumunu gösterir."""
    from retrieval import get_chunk_count

    db = Path(args.db) if args.db else DATABASE_PATH
    docs_folder = DOCS_DIR

    print()
    print("╔══════════════════════════════════════════════╗")
    print("║          LORA – Sistem Durumu                ║")
    print("╚══════════════════════════════════════════════╝")
    print()

    # Veritabanı durumu
    if db.exists():
        count = get_chunk_count(db)
        size_kb = db.stat().st_size / 1024
        print(f"  📦 Veritabanı: {db}")
        print(f"     → {count} parça | {size_kb:.1f} KB")
    else:
        print(f"  📦 Veritabanı: BULUNAMADI ({db})")
        print("     → 'python main.py ingest' çalıştırın")

    # Belge klasörü
    if docs_folder.exists():
        doc_files = list(docs_folder.rglob("*.md")) + list(docs_folder.rglob("*.txt"))
        print(f"  📄 Belgeler: {docs_folder}")
        print(f"     → {len(doc_files)} dosya")
    else:
        print(f"  📄 Belgeler: BULUNAMADI ({docs_folder})")

    # SDK durumu
    try:
        from foundry_local import FoundryLocalManager
        print("  🤖 Foundry Local SDK: YÜKLENDİ")
    except ImportError:
        print("  🤖 Foundry Local SDK: YÜKLENMEDİ")
        print("     → pip install foundry-local-sdk")

    print()


def main():
    parser = argparse.ArgumentParser(
        prog="lora",
        description="LORA – Local Offline Retrieval Assistant",
    )
    subparsers = parser.add_subparsers(dest="command", help="Alt komutlar")

    # ─── ingest ──────────────
    p_ingest = subparsers.add_parser("ingest", help="Belgeleri işle ve vektörleştir")
    p_ingest.add_argument("--folder", type=str, help="Belge klasörü yolu")
    p_ingest.add_argument("--db", type=str, help="Veritabanı yolu")
    p_ingest.add_argument("--no-reset", action="store_true",
                          help="Mevcut veritabanını silme, üstüne ekle")
    p_ingest.set_defaults(func=cmd_ingest)

    # ─── chat ────────────────
    p_chat = subparsers.add_parser("chat", help="CLI sohbet modu")
    p_chat.add_argument("--db", type=str, help="Veritabanı yolu")
    p_chat.set_defaults(func=cmd_chat)

    # ─── serve ───────────────
    p_serve = subparsers.add_parser("serve", help="Web sunucusunu başlat")
    p_serve.add_argument("--host", type=str, help="Sunucu adresi")
    p_serve.add_argument("--port", type=int, help="Sunucu portu")
    p_serve.add_argument("--debug", action="store_true", help="Debug modu")
    p_serve.set_defaults(func=cmd_serve)

    # ─── status ──────────────
    p_status = subparsers.add_parser("status", help="Sistem durumunu göster")
    p_status.add_argument("--db", type=str, help="Veritabanı yolu")
    p_status.set_defaults(func=cmd_status)

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        print("\n💡 İpucu: İlk kez mi çalıştırıyorsunuz?")
        print("   1. python main.py ingest   → Belgeleri işle")
        print("   2. python main.py serve    → Web arayüzünü başlat")
        print("   3. python main.py chat     → CLI sohbet modu\n")
        sys.exit(0)

    args.func(args)


if __name__ == "__main__":
    main()
