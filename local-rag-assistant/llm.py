"""
LLM Entegrasyon Modülü
======================
Foundry Local SDK üzerinden yerel Phi-3.5 Mini modeli ile
soru-cevap üretimi yapar.

SDK API:
  - FoundryLocalManager(chat_alias) → yerel sunucu başlatılır
  - manager.download_model(alias) → model indirilir
  - manager.load_model(alias) → model yüklenir
  - OpenAI(base_url=endpoint, api_key=api_key) → istemci
  - client.chat.completions.create(messages=[...]) → yanıt

Kullanım (test):
    python llm.py
"""

from typing import List, Dict

from config import (
    CHAT_MODEL_NAME,
    MAX_GENERATION_TOKENS,
)


# ─── Singleton Chat Client ──────────────────────────────────────

_chat_client = None
_manager = None
_active_device = None  # Hangi cihazda çalıştığını takip eder


def _try_load_model(manager, model_name, device=None):
    """Modeli belirtilen cihazda yüklemeyi dener.

    Args:
        manager: FoundryLocalManager instance
        model_name: Model alias veya ID
        device: DeviceType enum değeri (None=otomatik, GPU, CPU)

    Returns:
        Kullanılan device tipi (str)

    Raises:
        Exception: Model yüklenemezse
    """
    device_label = str(device) if device else "otomatik"
    print(f"[↓] Model kontrol ediliyor / indiriliyor: {model_name} (cihaz: {device_label})")
    manager.download_model(model_name, device=device)

    print(f"[⟳] Model yükleniyor: {model_name} (cihaz: {device_label})")
    manager.load_model(model_name, device=device)
    return device_label


def get_chat_client():
    """OpenAI uyumlu chat istemcisini singleton olarak döndürür.

    Strateji: Önce GPU (CUDA) ile dener, VRAM veya başka bir hata
    oluşursa otomatik olarak CPU'ya düşer (fallback).
    """
    global _chat_client, _manager, _active_device
    if _chat_client is not None:
        return _chat_client

    from foundry_local import FoundryLocalManager
    from foundry_local.models import DeviceType
    from openai import OpenAI

    # 1. Foundry servisini başlat (bootstrap=False: modeli henüz yükleme)
    print(f"[⟳] Foundry Local başlatılıyor ({CHAT_MODEL_NAME})...")
    try:
        _manager = FoundryLocalManager(alias_or_model_id=None, bootstrap=True)
    except RuntimeError as e:
        raise RuntimeError(
            f"Foundry servisi başlatılamadı. 'foundry' komutunun PATH'te "
            f"olduğundan ve Foundry Local'ın kurulu olduğundan emin olun.\n"
            f"Orijinal hata: {e}"
        ) from e

    # Servis URI kontrolü
    if not _manager.is_service_running():
        raise RuntimeError(
            "Foundry servisi çalışmıyor. Lütfen terminalde "
            "'foundry service start' komutunu çalıştırın."
        )
    print(f"[✓] Foundry servisi çalışıyor: {_manager.service_uri}")

    # 2. Önce GPU (CUDA) ile dene
    try:
        _active_device = _try_load_model(_manager, CHAT_MODEL_NAME, device=DeviceType.GPU)
        print(f"[✓] Model GPU üzerinde yüklendi.")
    except Exception as gpu_err:
        # GPU başarısız oldu → CPU fallback
        print(f"[⚠] GPU ile model yüklenemedi: {gpu_err}")
        print(f"[⟳] CPU'ya geçiliyor (fallback)...")
        try:
            _active_device = _try_load_model(_manager, CHAT_MODEL_NAME, device=DeviceType.CPU)
            print(f"[✓] Model CPU üzerinde yüklendi (fallback).")
        except Exception as cpu_err:
            raise RuntimeError(
                f"Model ne GPU ne de CPU üzerinde yüklenemedi.\n"
                f"GPU hatası: {gpu_err}\n"
                f"CPU hatası: {cpu_err}"
            ) from cpu_err

    # 3. OpenAI uyumlu istemciyi oluştur
    _chat_client = OpenAI(
        base_url=_manager.endpoint,
        api_key=_manager.api_key,
    )
    print(f"[✓] Chat modeli hazır: {CHAT_MODEL_NAME} (cihaz: {_active_device})")
    return _chat_client


# ─── Sistem Prompt'u ─────────────────────────────────────────────

def build_system_prompt() -> str:
    """Modelin davranışını belirleyen sistem talimatı."""
    return (
        "Sen LORA adında yerel ve çevrimdışı çalışan bir bilgi asistanısın.\n"
        "Görevin, sana sağlanan bağlam bilgilerini (context) kullanarak "
        "kullanıcıların sorularını doğru ve öz bir şekilde yanıtlamaktır.\n\n"
        "KESİN KURALLAR:\n"
        "1. SADECE sağlanan bağlam bilgisini kullan. Dış bilgi veya genel "
        "bilgiye başvurma.\n"
        "2. Yanıtında mutlaka kaynak belirtmelisin. Kaynak formatı: "
        "[Kaynak: dosya_adı]\n"
        "3. Eğer bağlam bilgisinde sorunun cevabı yoksa, dürüstçe "
        '"Bu konuda yerel bilgi tabanımda yeterli bilgi bulunamadı." de.\n'
        "4. Bilmediğin veya emin olmadığın bilgileri uydurma (halüsinasyon yapma).\n"
        "5. Yanıtını Türkçe ver. Teknik terimleri İngilizce olarak parantez "
        "içinde belirtebilirsin.\n"
        "6. Öz ve yapılandırılmış yanıtlar ver. Gerektiğinde madde işaretleri "
        "veya numaralı liste kullan.\n"
    )


# ─── Yanıt Üretimi ──────────────────────────────────────────────

def answer_query(
    user_query: str,
    context_chunks: List[Dict],
    max_tokens: int = MAX_GENERATION_TOKENS,
) -> Dict:
    """Kullanıcı sorusuna RAG tabanlı yanıt üretir.

    Returns:
        {"answer": str, "sources": list}
    """
    client = get_chat_client()

    # Bağlam metnini oluştur
    if context_chunks:
        context_parts = []
        for c in context_chunks:
            header = f"[Kaynak: {c['source']}"
            if c.get("title"):
                header += f" – {c['title']}"
            header += f"] (benzerlik: {c.get('similarity', '?')})"
            context_parts.append(f"{header}\n{c['chunk']}")
        context_text = "\n\n---\n\n".join(context_parts)
    else:
        context_text = "(Bağlam bilgisi bulunamadı.)"

    messages = [
        {"role": "system", "content": build_system_prompt()},
        {
            "role": "user",
            "content": (
                f"Bağlam Bilgisi:\n{context_text}\n\n"
                f"Soru: {user_query}"
            ),
        },
    ]

    # OpenAI uyumlu chat completion çağrısı
    response = client.chat.completions.create(
        model=CHAT_MODEL_NAME,
        messages=messages,
        max_tokens=max_tokens,
        temperature=0.3,
    )

    answer_text = response.choices[0].message.content

    # Kaynak listesini oluştur
    sources = []
    for c in context_chunks:
        sources.append({
            "source": c["source"],
            "title": c.get("title", ""),
            "similarity": c.get("similarity", 0),
            "preview": c["chunk"][:150] + ("…" if len(c["chunk"]) > 150 else ""),
        })

    return {
        "answer": answer_text.strip() if answer_text else "Yanıt üretilemedi.",
        "sources": sources,
    }


# ─── Hızlı Test ─────────────────────────────────────────────────

if __name__ == "__main__":
    sample_context = [
        {
            "source": "python_temelleri.md",
            "title": "Python Programlama Temelleri",
            "category": "Programlama",
            "chunk": (
                "Python, yüksek seviyeli, yorumlanan ve genel amaçlı bir "
                "programlama dilidir. 1991 yılında Guido van Rossum tarafından "
                "geliştirilmiştir."
            ),
            "similarity": 0.92,
        },
    ]
    q = "Python hangi yıl ortaya çıktı?"
    result = answer_query(q, sample_context)
    print("Yanıt:", result["answer"])
    print("Kaynaklar:", result["sources"])
