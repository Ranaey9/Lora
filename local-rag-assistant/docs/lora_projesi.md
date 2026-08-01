---
title: LORA Projesi Hakkında
category: Proje Bilgisi
id: KB-007
---

# LORA – Local Offline Retrieval Assistant

LORA, bilgisayar bilimleri öğrencileri tarafından geliştirilen tamamen çevrimdışı ve yerel bir yapay zeka asistanıdır. LORA ismi, Local Offline Retrieval Assistant kelimelerinin baş harflerinden oluşmaktadır.

## Projenin Amacı

LORA projesi, bir aylık yaz programı kapsamında başlangıç seviyesindeki bilgisayar bilimleri öğrencilerinin yapay zeka uygulaması geliştirme deneyimi kazanmasını amaçlamaktadır. Proje, Microsoft Foundry Local altyapısını kullanarak tamamen çevrimdışı çalışan bir soru-cevap asistanı oluşturmayı hedefler.

## Nasıl Çalışır?

LORA asistanı, RAG (Retrieval-Augmented Generation) tasarım kalıbını kullanır:
1. Kullanıcı bir soru sorar.
2. Soru, embedding modeli aracılığıyla anlamsal bir vektöre dönüştürülür.
3. Bu vektör, SQLite veritabanındaki belge vektörleri ile karşılaştırılır.
4. En alakalı belge parçaları (chunks) bulunur.
5. Bulunan belgeler, kullanıcının sorusu ile birlikte yerel dil modeline (Phi-3.5 Mini) gönderilir.
6. Model, sadece sağlanan bağlam bilgisini kullanarak bir yanıt üretir.
7. Yanıt, kaynak atıflarıyla birlikte kullanıcıya sunulur.

## Teknoloji Yığını

- **Microsoft Foundry Local**: Yerel cihazda LLM çalıştırmak için kullanılan çalışma zamanı ve SDK. İnternet bağlantısı gerektirmez, GPU zorunlu değildir.
- **Phi-3.5 Mini**: Microsoft tarafından geliştirilen küçük ama yetenekli bir dil modeli. Hız ve kalite dengesi iyi olduğu için bu projede tercih edilmiştir.
- **Qwen3 Embedding 0.6B**: Metin parçalarını anlamsal vektörlere dönüştürmek için kullanılan hafif embedding modeli.
- **SQLite**: Sunucusuz, tek dosyalı veritabanı motoru. Belge parçaları ve vektörleri saklamak için kullanılır.
- **Python**: Projenin ana programlama dili. Flask web çerçevesi ile web arayüzü sunulur.
- **Flask**: Hafif Python web çerçevesi. REST API ve web arayüzü sunmak için kullanılır.

## Proje Yapısı

LORA projesi modüler bir yapıya sahiptir:
- **config.py**: Tüm yapılandırma ayarları
- **ingestion.py**: Belge okuma, parçalama ve vektörleştirme
- **retrieval.py**: Sorgu vektörleştirme ve benzerlik araması
- **llm.py**: Dil modeli entegrasyonu ve yanıt üretimi
- **app.py**: Web sunucusu ve API uç noktaları
- **main.py**: CLI giriş noktası ve proje yönetimi

## Güvenlik ve Gizlilik

LORA tamamen yerel olarak çalıştığı için kullanıcı verileri cihazdan asla çıkmaz. Tüm işleme, model çıkarımı ve veri depolama yerel makinede gerçekleşir. Bu özellik, gizliliğe duyarlı kullanım senaryoları için idealdir.
