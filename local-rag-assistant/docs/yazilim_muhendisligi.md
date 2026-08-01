---
title: Yazılım Mühendisliği Prensipleri
category: Yazılım Mühendisliği
id: KB-005
---

# Yazılım Mühendisliği Prensipleri

Yazılım mühendisliği, yazılım sistemlerinin sistematik, disiplinli ve ölçülebilir bir yaklaşımla geliştirilmesi, işletilmesi ve bakımının yapılması ile ilgilenen mühendislik dalıdır.

## Yazılım Geliştirme Yaşam Döngüsü (SDLC)

Yazılım geliştirme yaşam döngüsü, bir yazılım projesinin başlangıcından sonuna kadar geçirdiği aşamaları tanımlar:
1. **Gereksinim Analizi**: Müşteri ihtiyaçlarının belirlenmesi ve belgelenmesi.
2. **Tasarım**: Sistem mimarisinin ve arayüzlerin planlanması.
3. **Kodlama (Implementasyon)**: Tasarımın programlama diline çevrilmesi.
4. **Test**: Yazılımın doğru çalıştığının doğrulanması.
5. **Dağıtım (Deployment)**: Yazılımın kullanıma sunulması.
6. **Bakım**: Hata düzeltme, güncelleme ve iyileştirme.

## Çevik (Agile) Metodolojiler

Çevik yazılım geliştirme, geleneksel şelale (waterfall) modeline alternatif olarak ortaya çıkmıştır. Temel prensipleri şunlardır: bireyler ve etkileşimler süreçlerden ve araçlardan daha önemlidir, çalışan yazılım kapsamlı belgelendirmeden daha önemlidir, müşteri ile işbirliği sözleşme müzakeresinden daha önemlidir ve değişime yanıt vermek bir planı takip etmekten daha önemlidir.

Scrum, en popüler çevik çerçevedir. Sprint adı verilen 2-4 haftalık döngüler halinde çalışır. Her sprint sonunda çalışan bir yazılım parçası teslim edilir. Günlük ayakta toplantılar (daily standup) ekip içi iletişimi güçlendirir. Product Owner iş gereksinimlerini yönetir, Scrum Master süreci kolaylaştırır ve Geliştirme Takımı ürünü oluşturur.

## Versiyon Kontrol Sistemleri

Git, dünyanın en yaygın kullanılan dağıtık versiyon kontrol sistemidir. Her geliştirici, projenin tam bir kopyasına (repository) sahiptir. Temel Git komutları: git init (yeni repo oluşturma), git add (değişiklikleri hazırlama), git commit (değişiklikleri kaydetme), git push (uzak repoya gönderme), git pull (uzak repodan alma), git branch (dal oluşturma) ve git merge (dalları birleştirme).

GitHub, GitLab ve Bitbucket gibi platformlar, Git tabanlı projelerin barındırılması ve işbirliği yapılması için web tabanlı hizmetler sunar. Pull Request (veya Merge Request) mekanizması, kod incelemesi (code review) sürecini kolaylaştırır.

## Tasarım Desenleri (Design Patterns)

Tasarım desenleri, yazılım geliştirmede sık karşılaşılan problemlere yeniden kullanılabilir çözümler sunar:
- **Singleton**: Bir sınıftan sadece bir örnek oluşturulmasını garanti eder. Veritabanı bağlantısı gibi paylaşılan kaynaklarda kullanılır.
- **Factory**: Nesne oluşturma mantığını alt sınıflara devreder, istemci kodunu somut sınıflardan bağımsız kılar.
- **Observer**: Bir nesnedeki değişikliklerin bağımlı nesnelere otomatik bildirilmesini sağlar. Olay tabanlı sistemlerde kullanılır.
- **MVC (Model-View-Controller)**: Uygulamayı veri (Model), sunum (View) ve kontrol mantığı (Controller) olarak üç katmana ayırır.

## Test Türleri

- **Birim Testi (Unit Test)**: Kodun en küçük birimlerini (fonksiyonlar, metotlar) izole olarak test eder.
- **Entegrasyon Testi**: Birden fazla birimin birlikte doğru çalıştığını doğrular.
- **Sistem Testi**: Tüm sistemin bir bütün olarak gereksinimlerini karşıladığını test eder.
- **Kabul Testi**: Yazılımın kullanıcı gereksinimlerini karşılayıp karşılamadığını doğrular.
