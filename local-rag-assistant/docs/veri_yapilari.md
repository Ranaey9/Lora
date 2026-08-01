---
title: Veri Yapıları ve Algoritmalar
category: Bilgisayar Bilimi
id: KB-002
---

# Veri Yapıları ve Algoritmalar

Veri yapıları, verilerin bellekte organize edilme biçimleridir. Doğru veri yapısı seçimi, programın performansını büyük ölçüde etkiler. Algoritmalar ise belirli bir problemi çözmek için izlenen adımların sıralı listesidir.

## Diziler (Arrays) ve Listeler

Dizi, aynı türdeki elemanların ardışık bellek konumlarında saklandığı veri yapısıdır. Python'da liste (list) yapısı, dinamik dizi olarak çalışır ve farklı türde elemanlar barındırabilir. Dizilere erişim O(1) zaman karmaşıklığına sahiptir çünkü indeks ile doğrudan erişim sağlanır. Ancak ekleme ve silme işlemleri dizinin ortasında yapıldığında O(n) zaman alır çünkü elemanların kaydırılması gerekir.

## Bağlı Listeler (Linked Lists)

Bağlı liste, her elemanın (düğüm) bir veri ve sonraki elemana referans içerdiği veri yapısıdır. Tek yönlü bağlı listede her düğüm sadece sonraki düğümü gösterir. Çift yönlü bağlı listede ise her düğüm hem önceki hem sonraki düğümü gösterir. Bağlı listelerde ekleme ve silme O(1) zamanda yapılabilir (konum biliniyorsa), ancak arama O(n) zaman alır çünkü sıralı erişim gerekir.

## Yığın (Stack) ve Kuyruk (Queue)

Yığın, LIFO (Last In, First Out – Son Giren İlk Çıkar) prensibine göre çalışan bir veri yapısıdır. Push işlemi elemanı en üste ekler, pop işlemi ise en üstteki elemanı çıkarır. Fonksiyon çağrı yığını (call stack), geri alma (undo) işlemleri ve parantez dengeleme gibi problemlerde kullanılır.

Kuyruk ise FIFO (First In, First Out – İlk Giren İlk Çıkar) prensibine göre çalışır. Enqueue işlemi kuyruğun sonuna eleman ekler, dequeue işlemi ise başından eleman çıkarır. İşlem sıralama, yazıcı kuyruğu ve BFS (Genişlik Öncelikli Arama) algoritmasında kullanılır.

## Ağaç Yapıları (Trees)

Ağaç, hiyerarşik bir veri yapısıdır. En üstteki düğüm kök (root) olarak adlandırılır. Her düğümün sıfır veya daha fazla alt düğümü (child) olabilir. İkili arama ağacı (BST), her düğümün sol alt ağacındaki tüm değerlerin düğümden küçük, sağ alt ağacındaki tüm değerlerin düğümden büyük olduğu bir ağaç yapısıdır. Dengeli bir BST'de arama, ekleme ve silme işlemleri O(log n) zaman alır.

## Sıralama Algoritmaları

Temel sıralama algoritmaları şunlardır:
- **Kabarcık Sıralama (Bubble Sort)**: Komşu elemanları karşılaştırıp yer değiştirir. Zaman karmaşıklığı O(n²). Eğitim amaçlı kullanılır.
- **Seçmeli Sıralama (Selection Sort)**: Her adımda en küçük elemanı bulup başa yerleştirir. Zaman karmaşıklığı O(n²).
- **Birleştirmeli Sıralama (Merge Sort)**: Böl ve yönet yaklaşımını kullanır. Diziyi ikiye böler, her parçayı sıralar ve birleştirir. Zaman karmaşıklığı O(n log n).
- **Hızlı Sıralama (Quick Sort)**: Bir pivot eleman seçip diğer elemanları pivottan küçük ve büyük olarak ayırır. Ortalama zaman karmaşıklığı O(n log n), en kötü durumda O(n²).

## Arama Algoritmaları

- **Doğrusal Arama (Linear Search)**: Elemanları baştan sona tek tek kontrol eder. Zaman karmaşıklığı O(n). Sırasız veriler için kullanılır.
- **İkili Arama (Binary Search)**: Sıralı bir dizide ortadaki elemanı kontrol ederek arama aralığını yarıya indirir. Zaman karmaşıklığı O(log n). Sadece sıralı dizilerde çalışır.
