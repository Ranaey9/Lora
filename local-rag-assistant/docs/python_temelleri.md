---
title: Python Programlama Temelleri
category: Programlama
id: KB-001
---

# Python Programlama Temelleri

Python, yüksek seviyeli, yorumlanan ve genel amaçlı bir programlama dilidir. 1991 yılında Guido van Rossum tarafından geliştirilmiştir. Python'un tasarım felsefesi, kod okunabilirliğini ön plana çıkarır ve girintileme (indentation) kullanarak kod bloklarını tanımlar.

## Veri Tipleri

Python'da temel veri tipleri şunlardır:
- **int**: Tam sayılar (örneğin: 42, -7, 0)
- **float**: Ondalıklı sayılar (örneğin: 3.14, -0.001)
- **str**: Metin dizileri (örneğin: "Merhaba Dünya")
- **bool**: Mantıksal değerler (True veya False)
- **list**: Sıralı ve değiştirilebilir koleksiyon ([1, 2, 3])
- **tuple**: Sıralı ve değiştirilemez koleksiyon ((1, 2, 3))
- **dict**: Anahtar-değer çiftlerinden oluşan koleksiyon ({"ad": "Ali", "yas": 20})
- **set**: Benzersiz elemanlardan oluşan sırasız koleksiyon ({1, 2, 3})

## Kontrol Yapıları

Python'da temel kontrol yapıları if-elif-else koşul blokları, for döngüsü ve while döngüsüdür. Bir for döngüsü genellikle bir liste veya aralık (range) üzerinde yineleme yapar. While döngüsü ise belirli bir koşul doğru olduğu sürece çalışmaya devam eder. Break ifadesi bir döngüyü erken sonlandırır, continue ifadesi ise mevcut yinelemeyi atlayarak bir sonrakine geçer.

## Fonksiyonlar

Fonksiyonlar, belirli bir görevi yerine getiren yeniden kullanılabilir kod bloklarıdır. Python'da def anahtar kelimesi ile tanımlanırlar. Fonksiyonlar parametre alabilir ve return ifadesi ile bir değer döndürebilir. Lambda fonksiyonları ise isimsiz, tek satırlık küçük fonksiyonlardır. Python'da fonksiyonlar birinci sınıf nesnelerdir, yani bir değişkene atanabilir, başka bir fonksiyona argüman olarak geçirilebilir veya bir fonksiyondan döndürülebilir.

## Dosya İşlemleri

Python'da dosya okuma ve yazma işlemleri open() fonksiyonu ile gerçekleştirilir. with bloğu kullanmak, dosyanın işlem sonunda otomatik olarak kapanmasını sağlar ve bu nedenle önerilen yöntemdir. Dosya modları arasında "r" (okuma), "w" (yazma - üzerine yazar), "a" (ekleme) ve "rb"/"wb" (ikili modlar) bulunur.

## Hata Yönetimi

Python'da hatalar try-except blokları ile yakalanır. try bloğu içindeki kod çalıştırılır; bir hata oluşursa except bloğu devreye girer. finally bloğu ise hata oluşsun veya oluşmasın her durumda çalışır. raise anahtar kelimesi ile kendi hatalarınızı da fırlatabilirsiniz. Python'da tüm hatalar Exception sınıfından türetilir.
