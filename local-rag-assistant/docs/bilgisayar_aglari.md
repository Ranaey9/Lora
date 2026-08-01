---
title: Bilgisayar Ağları Temelleri
category: Ağ Teknolojileri
id: KB-003
---

# Bilgisayar Ağları Temelleri

Bilgisayar ağı, iki veya daha fazla bilgisayarın kaynak paylaşımı ve iletişim amacıyla birbirine bağlandığı bir sistemdir. İnternet, dünyanın en büyük bilgisayar ağıdır.

## OSI Modeli

OSI (Open Systems Interconnection) modeli, ağ iletişimini yedi katmana ayırır:
1. **Fiziksel Katman**: Elektrik sinyalleri, kablolar ve donanım bağlantıları ile ilgilenir.
2. **Veri Bağlantı Katmanı**: MAC adresleri üzerinden yerel ağda çerçeve (frame) iletimi sağlar.
3. **Ağ Katmanı**: IP adresleri kullanarak farklı ağlar arasında paket yönlendirmesi yapar.
4. **Taşıma Katmanı**: TCP ve UDP protokolleri ile uçtan uca güvenilir veri aktarımı sağlar.
5. **Oturum Katmanı**: İletişim oturumlarının kurulması, yönetilmesi ve sonlandırılmasından sorumludur.
6. **Sunum Katmanı**: Veri formatlarının dönüştürülmesi, şifreleme ve sıkıştırma işlemlerini gerçekleştirir.
7. **Uygulama Katmanı**: HTTP, FTP, SMTP gibi son kullanıcı protokollerini içerir.

## TCP ve UDP

TCP (Transmission Control Protocol), bağlantı tabanlı bir protokoldür. Üçlü el sıkışma (three-way handshake) ile bağlantı kurar: SYN, SYN-ACK, ACK. Veri paketlerinin sırasını garantiler ve kayıp paketleri yeniden gönderir. Web tarayıcıları, e-posta ve dosya transferi gibi güvenilirlik gerektiren uygulamalarda kullanılır.

UDP (User Datagram Protocol), bağlantısız bir protokoldür. Paket teslimatını garanti etmez ve sıralama yapmaz. Ancak TCP'den daha hızlıdır çünkü bağlantı kurma ve hata kontrolü ek yükü yoktur. Video akışı, çevrimiçi oyunlar ve DNS sorguları gibi hız gerektiren uygulamalarda tercih edilir.

## IP Adresleme

IPv4 adresleri 32 bit uzunluğundadır ve dört adet 0-255 arasındaki sayı ile gösterilir (örnek: 192.168.1.1). Özel (private) IP adresleri yerel ağlarda kullanılır: 10.0.0.0/8, 172.16.0.0/12 ve 192.168.0.0/16 aralıkları özel adresler için ayrılmıştır. IPv6 ise 128 bit uzunluğunda adresler kullanır ve IPv4'ün adres tükenmesi sorununu çözmek için geliştirilmiştir.

## HTTP ve HTTPS

HTTP (HyperText Transfer Protocol), web üzerinde veri alışverişi için kullanılan protokoldür. İstemci (tarayıcı) bir istek (request) gönderir, sunucu bir yanıt (response) döndürür. Temel HTTP metotları GET (veri alma), POST (veri gönderme), PUT (güncelleme) ve DELETE (silme) dir. HTTPS ise HTTP'nin TLS/SSL şifrelemesi ile güvenli halidir ve günümüzde tüm modern web sitelerinde standart olarak kullanılmaktadır.

## DNS (Alan Adı Sistemi)

DNS, alan adlarını (örneğin www.example.com) IP adreslerine çeviren dağıtık bir veritabanı sistemidir. Bir kullanıcı bir web sitesine erişmek istediğinde, tarayıcı önce yerel DNS önbelleğini kontrol eder, bulamazsa DNS sunucusuna sorgu gönderir. DNS sunucusu, kök (root) sunuculardan başlayarak hiyerarşik bir şekilde alan adını çözümler.
