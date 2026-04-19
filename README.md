# SQL Injection Zaafiyet Simülasyonu

## Bu Proje Nedir? (Neyin Ne Olduğu)
Bu proje, web güvenliğinin en temel ve en kritik açıklarından biri olan **SQL Injection (SQL Enjeksiyonu)** zaafiyetinin nasıl oluştuğunu ve saldırganlar tarafından nasıl sömürüldüğünü uygulamalı olarak göstermek amacıyla hazırlanmış bir simülasyon kodudur. 

Proje kapsamında; gerçek bir veritabanı (SQLite) kullanılarak sahte bir kullanıcı tablosu oluşturulmuş ve güvenli olmayan bir giriş (login) mekanizması simüle edilmiştir.

## Neden Yapıldı? (Amacı)
Bu çalışmanın temel amaçları şunlardır:
1. **Güvensiz Kodlama Sonuçlarını Görmek:** Kullanıcıdan alınan verilerin doğrudan SQL sorgusuna eklenmesinin (String Concatenation) ne kadar büyük bir risk taşıdığını kanıtlamak.
2. **Mantıksal Sızma Yöntemini Anlamak:** Bir saldırganın şifre bilmeden sadece `' OR '1'='1` gibi mantıksal ifadelerle sistemi nasıl kandırabildiğini teknik olarak kavramak.
3. **Güvenli Yazılım Bilinci Geliştirmek:** Yazılım geliştirirken sadece fonksiyonelliğe değil, güvenlik katmanına (Parametreli Sorgular) odaklanmanın önemini vurgulamak.

## Nasıl Çalıştırılır?
Bilgisayarınızda Python yüklü olması yeterlidir. Terminal üzerinden şu komutla çalıştırılabilir:
`python sql_ornek.py`
