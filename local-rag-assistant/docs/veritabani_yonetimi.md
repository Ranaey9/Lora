---
title: Veritabanı Yönetim Sistemleri
category: Veritabanı
id: KB-004
---

# Veritabanı Yönetim Sistemleri

Veritabanı yönetim sistemi (VTYS veya DBMS), verilerin organize bir şekilde saklanması, yönetilmesi ve sorgulanması için kullanılan yazılımdır. Modern uygulamaların büyük çoğunluğu bir tür veritabanı kullanır.

## İlişkisel Veritabanları (RDBMS)

İlişkisel veritabanları, verileri tablolar (relations) halinde saklar. Her tablo satırlardan (kayıtlar/records) ve sütunlardan (alanlar/fields) oluşur. Tablolar arasındaki ilişkiler birincil anahtar (primary key) ve yabancı anahtar (foreign key) aracılığıyla kurulur. Popüler ilişkisel veritabanları arasında MySQL, PostgreSQL, SQLite, Oracle ve Microsoft SQL Server bulunur.

## SQL (Structured Query Language)

SQL, ilişkisel veritabanlarıyla etkileşim kurmak için kullanılan standart sorgulama dilidir. Temel SQL komutları şunlardır:

- **SELECT**: Veritabanından veri sorgulama. Örnek: SELECT ad, soyad FROM ogrenciler WHERE yas > 18;
- **INSERT**: Tabloya yeni kayıt ekleme. Örnek: INSERT INTO ogrenciler (ad, soyad, yas) VALUES ('Ali', 'Yılmaz', 20);
- **UPDATE**: Mevcut kayıtları güncelleme. Örnek: UPDATE ogrenciler SET yas = 21 WHERE ad = 'Ali';
- **DELETE**: Kayıt silme. Örnek: DELETE FROM ogrenciler WHERE id = 5;
- **CREATE TABLE**: Yeni tablo oluşturma.
- **ALTER TABLE**: Mevcut tablo yapısını değiştirme.
- **DROP TABLE**: Tabloyu tamamen silme.

## SQLite

SQLite, sunucusuz, yapılandırma gerektirmeyen, bağımsız bir ilişkisel veritabanı motorudur. Tüm veritabanı tek bir dosyada saklanır. Dünyanın en yaygın kullanılan veritabanı motorudur ve mobil uygulamalar, gömülü sistemler, masaüstü uygulamaları ve test ortamlarında sıkça tercih edilir. Python standart kütüphanesi sqlite3 modülü aracılığıyla SQLite desteği sunar, bu nedenle ek kurulum gerektirmez.

SQLite'ın avantajları şunlardır: sıfır yapılandırma gerektirir, tek bir dosyadan oluşur, platformlar arası taşınabilirdir, oldukça güvenilirdir ve çoğu kullanım senaryosu için yeterli performans sunar. Ancak eş zamanlı yazma işlemlerinde sınırlıdır ve çok büyük ölçekli uygulamalar için MySQL veya PostgreSQL gibi istemci-sunucu mimarisine sahip veritabanları tercih edilmelidir.

## NoSQL Veritabanları

NoSQL veritabanları, ilişkisel modelin dışında farklı veri modelleri sunar:
- **Belge Tabanlı (Document)**: MongoDB gibi. JSON benzeri belgeler halinde veri saklar.
- **Anahtar-Değer (Key-Value)**: Redis gibi. Basit anahtar-değer çiftleri saklar, çok hızlıdır.
- **Sütun Ailesi (Column-Family)**: Cassandra gibi. Büyük ölçekli dağıtık veriler için uygundur.
- **Graf (Graph)**: Neo4j gibi. Düğümler ve kenarlar arasındaki ilişkileri modellemek için kullanılır.

## İndeksleme

Veritabanı indeksleri, sorgu performansını artırmak için kullanılan veri yapılarıdır. Bir sütun üzerinde indeks oluşturulduğunda, veritabanı motoru tüm tabloyu taramak yerine indeksi kullanarak ilgili kayıtlara daha hızlı ulaşır. B-tree indeksleri en yaygın kullanılan indeks türüdür. Ancak indeksler ek depolama alanı gerektirir ve yazma işlemlerini yavaşlatabilir, bu nedenle sadece sık sorgulanan sütunlarda oluşturulmalıdır.
