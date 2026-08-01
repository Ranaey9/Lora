---
title: Yapay Zeka ve Makine Öğrenmesi
category: Yapay Zeka
id: KB-006
---

# Yapay Zeka ve Makine Öğrenmesi

Yapay zeka (YZ), bilgisayar sistemlerinin insan benzeri zeki davranışlar sergilemesini sağlayan bilim dalıdır. Makine öğrenmesi (MÖ) ise yapay zekanın bir alt alanıdır ve bilgisayarların açıkça programlanmadan verilerden öğrenmesini sağlar.

## Makine Öğrenmesi Türleri

### Denetimli Öğrenme (Supervised Learning)
Etiketlenmiş verilerle model eğitilir. Her girdi için doğru çıktı bilinir. Model, girdi-çıktı ilişkisini öğrenir ve yeni verilere genelleme yapar. Sınıflandırma (classification) ve regresyon (regression) problemleri bu kategoriye girer. Örneğin, e-postaların spam/spam değil olarak sınıflandırılması veya ev fiyatlarının tahmin edilmesi.

### Denetimsiz Öğrenme (Unsupervised Learning)
Etiketsiz verilerle çalışır. Model, verideki gizli yapıları ve kalıpları keşfetmeye çalışır. Kümeleme (clustering), boyut azaltma (dimensionality reduction) ve ilişkilendirme kuralları bu kategorideki başlıca tekniklerdir. Örneğin, müşterilerin alışveriş alışkanlıklarına göre gruplandırılması.

### Pekiştirmeli Öğrenme (Reinforcement Learning)
Bir ajan, çevresiyle etkileşime girerek ödül sinyalleri aracılığıyla öğrenir. Her eylemden sonra çevreden bir ödül veya ceza alır ve zamanla toplam ödülü maksimize eden stratejiyi öğrenir. Oyun oynama, robot kontrolü ve otonom araç yönetimi gibi alanlarda kullanılır.

## Derin Öğrenme (Deep Learning)

Derin öğrenme, yapay sinir ağlarının birden fazla katmanla kullanılmasıdır. Temel yapı taşı yapay nöron (perceptron) dur: girdileri ağırlıklarla çarpar, toplar, bir aktivasyon fonksiyonundan geçirir ve çıktı üretir. Birden fazla nöronun katmanlar halinde düzenlenmesiyle yapay sinir ağları oluşur.

Önemli derin öğrenme mimarileri şunlardır:
- **CNN (Evrişimli Sinir Ağları)**: Görüntü tanıma ve işleme için tasarlanmıştır. Evrişim katmanları görüntüdeki özellikleri (kenarlar, dokular, nesneler) hiyerarşik olarak öğrenir.
- **RNN (Tekrarlayan Sinir Ağları)**: Sıralı veriler (metin, zaman serileri) için uygundur. LSTM ve GRU gibi varyantları uzun vadeli bağımlılıkları öğrenebilir.
- **Transformer**: Dikkat (attention) mekanizmasını kullanır ve paralel işleme sayesinde RNN'lerden çok daha hızlıdır. GPT, BERT ve modern büyük dil modelleri Transformer mimarisine dayanır.

## Büyük Dil Modelleri (LLM)

Büyük dil modelleri, milyarlarca parametre ile eğitilmiş Transformer tabanlı modellerdir. Bu modeller metin üretme, çeviri, özetleme, soru yanıtlama ve kod yazma gibi çeşitli doğal dil işleme görevlerini gerçekleştirebilir. GPT serisi, Llama, Phi ve Gemini modern LLM örnekleridir.

## RAG (Retrieval-Augmented Generation)

RAG, bir dil modelinin yanıtlarını harici bir bilgi tabanından elde edilen bilgilerle destekleyen bir yapay zeka tasarım kalıbıdır. Üç adımdan oluşur: Retrieve (ilgili belgeleri bul), Augment (bulunan bilgiyi modelin girdisine ekle), Generate (model güçlendirilmiş girdiyle yanıt üretir). RAG sayesinde model halüsinasyon yapmaz çünkü yanıtlarını gerçek belgelere dayandırır. Kaynak atıfı yapılabilir ve bilgi tabanı güncellenerek modelin bilgisi güncel tutulabilir.

## Embedding (Gömme Vektörleri)

Embedding, metin, görüntü veya diğer verilerin anlamsal olarak zengin sayısal vektör temsillerine dönüştürülmesidir. Benzer anlamlı metinler birbirine yakın vektörler üretir. Bu özellik, anlamsal arama (semantic search), öneri sistemleri ve RAG uygulamalarında kullanılır. Kosinüs benzerliği, iki vektör arasındaki açının kosinüsünü hesaplayarak benzerlik ölçümü yapar ve -1 ile 1 arasında bir değer döndürür (1 = tamamen benzer, 0 = ilgisiz, -1 = tamamen zıt).
