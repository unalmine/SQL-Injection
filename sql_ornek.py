import sqlite3

# --- BÖLÜM 1: SAHTE BİR VERİTABANI OLUŞTURMA ---
# Bilgisayarda dosya kaplamayan, sadece o anlık hafızada çalışan bir veritabanı açıyoruz.
baglanti = sqlite3.connect(':memory:')
islem = baglanti.cursor()

# "Kullanicilar" adında bir tablo oluşturup içine örnek bir veri (Admin) ekliyoruz.
# Gerçek bir web sitesinde bu veriler siz kayıt olduğunuzda oluşur.
islem.execute("CREATE TABLE kullanicilar (id INTEGER, kullanici_adi TEXT, sifre TEXT)")
islem.execute("INSERT INTO kullanicilar VALUES (1, 'admin', 'CokGizliSifre123!')")
islem.execute("INSERT INTO kullanicilar VALUES (2, 'mine', 'mine123')")
baglanti.commit()

# --- BÖLÜM 2: ZAAFİYETLİ GİRİŞ FONKSİYONU ---
def guvensiz_giris_yap(kullanici_adi):
    # DİKKAT: Zaafiyet tam olarak burada başlıyor!
    # Kullanıcıdan gelen metni directly (doğrudan) SQL sorgusunun içine f-string ile yapıştırıyoruz.
    # Bu, "Kutucuğa ne yazarsan onu kod olarak kabul et" demektir.
    sorgu = f"SELECT * FROM kullanicilar WHERE kullanici_adi = '{kullanici_adi}'"
    
    # Hocaya göstermek için o an çalışan sorguyu terminale yazdırıyoruz
    print(f"\n[Sistem] Veritabanına gönderilen SQL Sorgusu: \n{sorgu}")
    
    # Sorguyu veritabanına gönderip çalıştırıyoruz
    islem.execute(sorgu)
    kullanici = islem.fetchone() # Eşleşen bir veri var mı?
    
    if kullanici:
        print(f"[Sonuç] GİRİŞ BAŞARILI! Hoş geldin, {kullanici[1]}! 🚨 (Sisteme sızıldı)")
    else:
        print("[Sonuç] Giriş Başarısız. Kullanıcı adı bulunamadı.")

# --- BÖLÜM 3: TEST AŞAMASI ---
print("--- SQL INJECTION TESTİ BAŞLIYOR ---")

# 1. Senaryo: Normal Bir Kullanıcı Girişi
print("\n--- 1. Senaryo: Normal bir kullanıcı giriş yapıyor ---")
guvensiz_giris_yap("mine")

# 2. Senaryo: Hacker'ın Sızma Denemesi (İŞTE O AN!)
print("\n--- 2. Senaryo: Hacker, şifreyi bilmeden sızmaya çalışıyor ---")
# Hacker, kutuya sadece isim değil, o meşhur "' OR '1'='1" kodunu yazıyor.
hacker_tuzagi = "' OR '1'='1"
guvensiz_giris_yap(hacker_tuzagi)