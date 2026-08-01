# 🧠 LORA – Local Offline Retrieval Assistant

Microsoft Foundry Local ile tamamen çevrimdışı çalışan, bilgi tabanı belgelerinden kaynak göstererek cevap veren bir soru-cevap asistanı.

Microsoft Türkiye CSU Summer School 2026 programı kapsamında geliştirilmiştir.
Geliştiren: **Rana** (Yazılım Mühendisliği öğrencisi)

## Ne Yapar?

Bilgisayarında bulunan ders notlarını (Markdown ve txt dosyaları) tarar, sorduğun soruya anlamca en yakın paragrafları bulur ve yerel bir dil modeline bu paragrafları vererek kaynaklı bir cevap ürettirir. İnternet bağlantısı gerekmez — model, veritabanı ve tüm hesaplama kendi bilgisayarında çalışır.

Örnek:

```
Soru: Python'da list ve tuple arasındaki fark nedir?

Cevap: List değiştirilebilir (mutable) bir veri yapısıyken, tuple değiştirilemez
(immutable) bir veri yapısıdır. List'ler köşeli parantez [], tuple'lar ise normal
parantez () ile tanımlanır. Tuple'lar değiştirilemez olduğu için daha hızlıdır
ve dictionary key'i olarak kullanılabilir.
(Kaynak: veri_yapilari.md)
```

## Nasıl Çalışır? (RAG Mimarisi)

1. **Ingestion** (`ingestion.py`): `docs/` klasöründeki md/txt dosyaları paragraflara
   bölünür, her paragraf `sentence-transformers` embedding modeliyle (all-MiniLM-L6-v2)
   vektöre çevrilir ve SQLite veritabanına (`database/rag_store.db`) kaydedilir.

2. **Retrieve** (`retrieval.py`): Kullanıcının sorusu da aynı modelle vektöre çevrilir;
   kosinüs benzerliği ile veritabanındaki en ilgili 3 paragraf bulunur.

3. **Eşik kontrolü**: En iyi benzerlik puanı `MIN_SIMILARITY_THRESHOLD` (0.1) altındaysa
   sonuç filtrelenir (uydurma önleme).

4. **Augment + Generate** (`llm.py`): İlgili paragraflar sistem talimatıyla birlikte
   Foundry Local üzerinden Phi-3.5 Mini modeline verilir; model yalnızca bu bağlamı
   kullanarak Türkçe cevap üretir ve kaynak dosyayı belirtir.

```
Kullanıcı → Tarayıcı (index.html)
               ↓ HTTP POST /api/chat
             Flask Sunucu (app.py)
               ↓
             Retrieval (retrieval.py)
               ↓ sorgu → embedding → kosinüs benzerliği
             SQLite Veritabanı (rag_store.db)
               ↓ en alakalı parçalar
             LLM (llm.py)
               ↓ sistem prompt + bağlam + soru
             Foundry Local SDK → Phi-3.5 Mini
               ↓
             Yanıt + Kaynak Atıfları → Tarayıcı
```

## Kurulum ve Çalıştırma

Gereksinimler: macOS veya Windows, Python 3.10+, ~8 GB boş disk (modeller için), 16 GB+ RAM önerilir.

```bash
# Bağımlılıkları yükle
pip install -r requirements.txt

# Foundry Local kur (macOS)
brew install microsoft/foundry-local/foundry-local
# Windows: winget install Microsoft.FoundryLocal

# 1) Bilgi bankasını oluştur (docs/ klasöründeki belgeleri işler)
python main.py ingest

# 2) Web arayüzünü başlat
python main.py serve

# veya CLI sohbet modunu başlat
python main.py chat
```

İlk çalıştırmada modeller otomatik indirilir (tek seferlik). Kendi notlarını kullanmak için `docs/` klasörüne md/txt dosyalarını koyup `python main.py ingest` komutunu yeniden çalıştırman yeterli.

## Dosyalar

| Dosya | Açıklama |
|-------|----------|
| `config.py` | Merkezi yapılandırma (model adları, chunk boyutu, port vb.) |
| `ingestion.py` | Belge okuma, YAML front-matter ayrıştırma, parçalama, vektörleştirme |
| `retrieval.py` | Sorgu vektörleştirme, kosinüs benzerliği hesaplama, sonuç sıralama |
| `llm.py` | Foundry Local LLM entegrasyonu (GPU→CPU otomatik geçiş) |
| `app.py` | Flask web sunucusu ve REST API (`/api/chat`, `/api/status`, `/api/upload`) |
| `main.py` | CLI giriş noktası (ingest / chat / serve / status komutları) |
| `templates/index.html` | Premium glassmorphism web arayüzü |
| `docs/` | Bilgi tabanı belgeleri (7 adet Markdown dosyası) |
| `requirements.txt` | Python bağımlılıkları |

## Test Sonuçları ve Tasarım Kararları

- **Model seçimi**: Phi-3.5 Mini, Türkçe'de kabul edilebilir kalitede yanıt üretmektedir.
  Daha küçük modeller hız kazandırsa da kalite düşmektedir (küçük model = hız, büyük model = kalite ödünleşimi).
- **Embedding modeli**: `all-MiniLM-L6-v2` (sentence-transformers) tamamen yerel ve çevrimdışı çalışır.
  384 boyutlu vektörler üretir, Türkçe metinlerde yeterli performans gösterir.
- **Uydurma önleme**: Benzerlik puanı eşiği sayesinde bot, bilgi bankasında olmayan konularda
  cevap uydurmak yerine dürüstçe bilgi bulunamadığını belirtir.
- **GPU/CPU fallback**: Model önce GPU'da yüklenmeye çalışılır; VRAM yetersizse otomatik
  olarak CPU'ya düşer. Kullanıcının müdahalesine gerek kalmaz.
- **Web arayüzü**: Çalışma sırasında yeni belge yükleme (upload) desteği vardır;
  `python main.py ingest` tekrar çalıştırmaya gerek kalmadan bilgi tabanı genişletilebilir.

## Kaynaklar

- [Microsoft Learn — Get started with Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started)
- [Microsoft Learn — Tutorial: Build a RAG application](https://learn.microsoft.com/en-us/azure/foundry-local/tutorials/tutorial-build-rag-app)
- [Foundry Local SDK Reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Sentence-Transformers Dokümantasyonu](https://www.sbert.net/)
