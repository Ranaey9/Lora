# 🧠 LORA – Local Offline Retrieval Assistant

<div align="center">

**Tamamen çevrimdışı çalışan, Microsoft Foundry Local ile güçlendirilmiş yerel bir RAG (Retrieval-Augmented Generation) bilgi asistanı.**

İnternet bağlantısı gerektirmeden, kendi belgeleriniz üzerinden sorularınıza kaynak atıflı yanıtlar üretir.

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-Web_Arayüzü-000000?style=for-the-badge&logo=flask)](https://flask.palletsprojects.com)
[![SQLite](https://img.shields.io/badge/SQLite-Vektör_Deposu-003B57?style=for-the-badge&logo=sqlite)](https://sqlite.org)
[![Foundry Local](https://img.shields.io/badge/Foundry_Local-Phi--3.5_Mini-0078D4?style=for-the-badge&logo=microsoft)](https://github.com/microsoft/foundry-local)
[![License](https://img.shields.io/badge/Lisans-MIT-green?style=for-the-badge)](LICENSE)

</div>

---

## 📖 İçindekiler

- [Mimari](#-mimari)
- [Teknoloji Yığını](#-teknoloji-yığını)
- [Proje Yapısı](#-proje-yapısı)
- [Hızlı Başlangıç](#-hızlı-başlangıç)
- [Kullanım](#-kullanım)
- [API Referansı](#-api-referansı)
- [Özelleştirme](#-özelleştirme)
- [Teknik Detaylar](#-teknik-detaylar)
- [Sıkça Sorulan Sorular (SSS)](#-sıkça-sorulan-sorular-sss)
- [Sorun Giderme](#-sorun-giderme)
- [Katkı Rehberi](#-katkı-rehberi)
- [Gizlilik](#-gizlilik)
- [Kaynaklar](#-kaynaklar)

---

## 🏗️ Mimari

LORA, klasik bir RAG boru hattı (pipeline) mimarisine sahiptir. Kullanıcı sorusu önce anlamsal vektöre dönüştürülür, veritabanında en yakın belge parçaları bulunur ve bu bağlam ile birlikte yerel LLM'e gönderilerek kaynak atıflı yanıt üretilir.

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

---

## 🔧 Teknoloji Yığını

| Katman         | Teknoloji                         | Amaç                                    |
|----------------|-----------------------------------|------------------------------------------|
| **AI Model**   | Foundry Local + Phi-3.5 Mini      | Yerel cihazda çevrimdışı LLM çıkarımı   |
| **Embedding**  | Sentence-Transformers (all-MiniLM-L6-v2) | Metin → 384 boyutlu anlamsal vektör dönüşümü |
| **Veritabanı** | SQLite                            | Sunucusuz, tek dosyalı vektör deposu     |
| **Sunucu**     | Python + Flask                    | REST API ve web arayüzü                  |
| **Arayüz**     | Tek HTML dosyası                  | Premium glassmorphism tasarım            |

---

## 📁 Proje Yapısı

```
local-rag-assistant/
├── config.py               # Merkezi yapılandırma (model adları, chunk boyutu, port vb.)
├── ingestion.py            # Belge okuma, YAML front-matter ayrıştırma, parçalama, vektörleştirme
├── retrieval.py            # Sorgu vektörleştirme, kosinüs benzerliği ve sonuç sıralama
├── llm.py                  # Foundry Local LLM entegrasyonu (GPU/CPU fallback)
├── app.py                  # Flask web sunucusu ve REST API uç noktaları
├── main.py                 # CLI giriş noktası (ingest / chat / serve / status)
├── requirements.txt        # Python bağımlılıkları
├── docs/                   # Bilgi tabanı belgeleri (.md / .txt)
│   ├── python_temelleri.md
│   ├── veri_yapilari.md
│   ├── bilgisayar_aglari.md
│   ├── veritabani_yonetimi.md
│   ├── yazilim_muhendisligi.md
│   ├── yapay_zeka.md
│   └── lora_projesi.md
├── templates/
│   └── index.html          # Premium web arayüzü (tek dosya, ~38KB)
└── database/
    └── rag_store.db        # Çalışma zamanında oluşturulur
```

---

## 🚀 Hızlı Başlangıç

### Ön Gereksinimler

- **Python 3.10+**
- **Foundry Local CLI** (yerel LLM çıkarımı için)

### 1. Depoyu Klonlayın

```bash
git clone <repo-url>
cd local-rag-assistant
```

### 2. Sanal Ortam ve Bağımlılıklar

```bash
# Sanal ortam oluştur
python -m venv venv
source venv/bin/activate      # macOS / Linux
# Windows: venv\Scripts\activate

# Bağımlılıkları yükle
pip install -r requirements.txt
```

### 3. Foundry Local CLI Kurulumu (ilk kez)

```bash
# macOS
brew install microsoft/foundry-local/foundry-local

# Windows
winget install Microsoft.FoundryLocal
```

### 4. Belgeleri İşleyin

```bash
python main.py ingest
```

Bu komut:
1. `docs/` klasöründeki tüm `.md` ve `.txt` dosyalarını okur
2. YAML front-matter meta bilgisini ayıklar
3. Metni örtüşmeli parçalara (chunk) böler
4. Her parçayı `all-MiniLM-L6-v2` modeli ile 384 boyutlu vektöre dönüştürür
5. Parça metinlerini ve vektörlerini SQLite veritabanına yazar

### 5. Başlatın

```bash
# Web arayüzü (önerilen)
python main.py serve

# veya CLI sohbet modu
python main.py chat
```

Tarayıcınızda [http://127.0.0.1:3000](http://127.0.0.1:3000) adresini açın.

---

## 💡 Kullanım

### CLI Komutları

| Komut                       | Açıklama                              |
|-----------------------------|---------------------------------------|
| `python main.py ingest`     | Belgeleri işle ve vektörleştir        |
| `python main.py serve`      | Web sunucusunu başlat                 |
| `python main.py chat`       | İnteraktif CLI sohbet modu            |
| `python main.py status`     | Sistem durumunu göster (DB, model, belgeler) |

### Gelişmiş Seçenekler

```bash
# Özel belge klasörü ve veritabanı yolu
python main.py ingest --folder ./my_docs --db ./my_db.db

# Mevcut veritabanının üstüne ekle (silmeden)
python main.py ingest --no-reset

# Farklı port ve debug modu ile başlat
python main.py serve --port 8080 --debug

# Farklı veritabanı ile CLI sohbet
python main.py chat --db ./my_db.db
```

### Web Arayüzü

Web arayüzü, premium glassmorphism tasarıma sahip tek bir HTML dosyasıdır. Aşağıdaki özellikleri sunar:

- 💬 **Gerçek zamanlı soru-cevap** — Sorularınıza kaynak atıflı yanıtlar
- 📄 **Belge yükleme** — Çalışma sırasında yeni belgeler ekleyin (📄 butonu)
- 📊 **Sistem durumu** — Veritabanı istatistikleri ve model bilgisi
- 🌙 **Koyu tema** — Göz yormayan modern tasarım

---

## 📡 API Referansı

LORA, Flask tabanlı REST API üzerinden dış uygulamalarla entegre edilebilir.

### `POST /api/chat` — Soru-Cevap

Kullanıcı sorusuna RAG tabanlı yanıt üretir.

**İstek:**
```json
{
  "query": "Python nedir?",
  "top_k": 3
}
```

**Yanıt:**
```json
{
  "status": "ok",
  "answer": "Python, yüksek seviyeli bir programlama dilidir. [Kaynak: python_temelleri.md]",
  "sources": [
    {
      "source": "python_temelleri.md",
      "title": "Python Programlama Temelleri",
      "similarity": 0.92,
      "preview": "Python, yüksek seviyeli, yorumlanan ve genel amaçlı bir programlama dilidir…"
    }
  ],
  "chunk_count": 42
}
```

### `GET /api/status` — Sistem Durumu

```json
{
  "status": "ok",
  "database_exists": true,
  "chunk_count": 42,
  "document_count": 7,
  "sdk_available": true,
  "active_device": "DeviceType.GPU",
  "db_size_kb": 856.2
}
```

### `POST /api/upload` — Belge Yükleme

Çalışma sırasında yeni `.md` veya `.txt` dosyası yükler, otomatik olarak parçalar ve vektörleştirir.

**İstek:** `multipart/form-data` — `file` alanı ile gönderilir.

**Yanıt:**
```json
{
  "status": "ok",
  "message": "'yeni_belge.md' başarıyla yüklendi ve 5 parça eklendi.",
  "filename": "yeni_belge.md",
  "chunks_added": 5
}
```

> **Not:** Maksimum dosya boyutu 16 MB'dir. Sadece `.txt` ve `.md` uzantılı dosyalar kabul edilir.

---

## 🎨 Özelleştirme

### Kendi Belgelerinizi Ekleyin

1. `docs/` klasörüne `.md` veya `.txt` dosyaları ekleyin
2. `python main.py ingest` çalıştırın
3. Ya da web arayüzündeki 📄 butonuyla çalışma sırasında yükleyin

### YAML Front-Matter (isteğe bağlı)

Belgelerinize meta bilgi ekleyerek arama sonuçlarında başlık ve kategori görüntülenebilir:

```yaml
---
title: Belge Başlığı
category: Kategori Adı
id: KB-001
---
# İçerik burada başlar...
```

### Model Değiştirme

`config.py` dosyasında model adlarını değiştirebilirsiniz:

```python
# Chat modeli (Foundry Local üzerinden)
CHAT_MODEL_NAME = "phi-3.5-mini"

# Embedding modeli (sentence-transformers, tamamen yerel)
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"
```

### Retrieval Parametreleri

```python
CHUNK_MAX_TOKENS = 200   # Parça boyutu (kelime sayısı)
CHUNK_OVERLAP = 25       # Parçalar arası örtüşme
TOP_K = 3                # Getirilecek en alakalı parça sayısı
MIN_SIMILARITY_THRESHOLD = 0.1  # Minimum benzerlik skoru eşiği
MAX_GENERATION_TOKENS = 512     # LLM'in üretebileceği maksimum token
```

### Sunucu Ayarları

```python
WEB_HOST = "127.0.0.1"   # Varsayılan adres
WEB_PORT = 3000           # Varsayılan port
WEB_DEBUG = False          # Debug modu
```

---

## ⚙️ Teknik Detaylar

### RAG Boru Hattı (Pipeline)

1. **Belge İşleme (Ingestion)**
   - Dosyalar `docs/` klasöründen okunur (`.md`, `.txt`)
   - YAML front-matter ayrıştırılarak meta bilgiler çıkarılır
   - Metin, `CHUNK_MAX_TOKENS` kelime uzunluğunda örtüşmeli parçalara bölünür
   - Her parça, `sentence-transformers/all-MiniLM-L6-v2` modeli ile 384 boyutlu vektöre dönüştürülür
   - Parçalar ve vektörler JSON formatında SQLite veritabanına yazılır

2. **Arama (Retrieval)**
   - Kullanıcı sorgusu aynı embedding modeli ile vektöre dönüştürülür
   - Tüm veritabanı parçaları yüklenir
   - Saf Python ile kosinüs benzerliği hesaplanır (`numpy` kullanılmaz)
   - `MIN_SIMILARITY_THRESHOLD` altındaki sonuçlar filtrelenir
   - En yüksek benzerlik skoruna sahip `TOP_K` parça döndürülür

3. **Yanıt Üretimi (Generation)**
   - Sistem prompt'u, bağlam parçaları ve kullanıcı sorusu birleştirilir
   - Foundry Local SDK üzerinden OpenAI uyumlu API ile Phi-3.5 Mini'ye gönderilir
   - Model, kaynak atıflı Türkçe yanıt üretir

### GPU/CPU Fallback Mekanizması

LLM modülü akıllı bir cihaz yönetimi stratejisi kullanır:

1. Önce **GPU (CUDA)** ile model yüklenmesini dener
2. GPU başarısız olursa (VRAM yetersizliği vb.) otomatik olarak **CPU'ya düşer**
3. Aktif cihaz bilgisi `_active_device` değişkeninde takip edilir ve `/api/status` endpoint'inden sorgulanabilir

### Singleton Pattern

- **Embedding modeli** (`retrieval.py`): İlk sorguda yüklenir, sonraki sorgularda tekrar kullanılır
- **Chat client** (`llm.py`): Foundry Local bağlantısı bir kez kurulur ve tüm istekler boyunca açık kalır
- Bu sayede ilk istek dışında ek yükleme gecikmesi olmaz

---

## ❓ Sıkça Sorulan Sorular (SSS)

**S: İnternet bağlantısı gerekli mi?**
> Hayır. İlk kurulumda modellerin indirilmesi için internet gerekir, ancak sonrasında LORA tamamen çevrimdışı çalışır.

**S: Hangi dosya formatları destekleniyor?**
> Şu anda `.md` (Markdown) ve `.txt` (düz metin) dosyaları desteklenmektedir.

**S: Maksimum dosya boyutu nedir?**
> Web arayüzü üzerinden yüklenen dosyalar için 16 MB limiti vardır. CLI ile işlenen dosyalarda böyle bir sınır yoktur.

**S: Kendi modelimi kullanabilir miyim?**
> Evet. `config.py`'deki `CHAT_MODEL_NAME` değerini Foundry Local'ın desteklediği herhangi bir model alias'ı ile değiştirebilirsiniz. Embedding modeli için `EMBEDDING_MODEL_NAME`'i herhangi bir `sentence-transformers` modeli ile değiştirebilirsiniz.

**S: Veritabanı nerede saklanıyor?**
> `database/rag_store.db` dosyasında. Bu dosya ilk `ingest` komutunda otomatik oluşturulur.

---

## 🔧 Sorun Giderme

| Sorun | Çözüm |
|-------|-------|
| `Veritabanı bulunamadı` | `python main.py ingest` çalıştırarak belgeleri işleyin |
| `Foundry servisi başlatılamadı` | `foundry` komutunun PATH'te olduğundan emin olun |
| `Foundry servisi çalışmıyor` | Terminalde `foundry service start` çalıştırın |
| GPU ile model yüklenemedi | Otomatik CPU fallback devreye girer; VRAM'inizi kontrol edin |
| `sentence-transformers` hatası | `pip install sentence-transformers` ile yeniden kurun |
| Port zaten kullanılıyor | `python main.py serve --port 8080` ile farklı port deneyin |

---

## 🤝 Katkı Rehberi

1. Bu depoyu fork'layın
2. Özellik dalı oluşturun (`git checkout -b feature/yeni-ozellik`)
3. Değişikliklerinizi commit edin (`git commit -m 'Yeni özellik eklendi'`)
4. Dalınıza push edin (`git push origin feature/yeni-ozellik`)
5. Pull Request açın

---

## 🔒 Gizlilik

LORA **tamamen yerel** olarak çalışır:

- ✅ Tüm model çıkarımı cihazınızda gerçekleşir
- ✅ Belgeleriniz asla dışarı gönderilmez
- ✅ Vektör veritabanı yerel dosya sistemindedir
- ✅ İnternet bağlantısı gerekmez (ilk kurulum sonrası)
- ✅ Üçüncü parti telemetri veya veri toplama yoktur

---

## 📚 Kaynaklar

- [Microsoft Foundry Local Dokümantasyonu](https://learn.microsoft.com/en-us/ai/foundry-local/)
- [Building Your First Local RAG Application](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/building-your-first-local-rag-application-with-foundry-local/4501968)
- [Foundry Local GitHub](https://github.com/microsoft/foundry-local)
- [Sentence-Transformers Dokümantasyonu](https://www.sbert.net/)
- [all-MiniLM-L6-v2 Model Kartı](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)

---

<div align="center">

🧠 **LORA** — Verileriniz sizin, yanıtlarınız da sizin.

</div>
