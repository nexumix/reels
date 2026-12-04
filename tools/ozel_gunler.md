# Önemli Gün / Hafta / Bayram Takvimi (kullanıcı talebi 22.11.2026 — ATLANMAZ)

KURAL: Takvimdeki gün geldiğinde ilgili hesap(lar)ın kutlama/anma reels'i **gece 00:01'de** yayında olur.
- Hazırlık: bir önceki gün AKŞAM slotu (20:17) yarın özel gün mü bakar → kutlama reels'lerini render eder, `tools/ozel_kuyruk.json`'a yazar ve push eder (video_url = render commit SHA'lı raw URL, caption, hesap id).
- Render job dosyaları normal jobs/YYYY-MM-DD_ozel_<hesap>.json olarak push edilir (render otomatik). Yayın: "Özel gün 00:01" görevi kuyruktaki o tarihe ait videoları hemen paylaşır, kuyruğu "posted" işaretler. Kuyruk boşsa sessizce biter.
- Dini bayram tarihleri hazırlık günü WebSearch ile (Diyanet) TEYİT edilir.
- Görsel/ton: zarif, sade, premium. Dini bayramlarda sadece "Bayramınız kutlu olsun" tarzı tebrik; dini yapı fotoğrafı, ayet/dua, dini sembol YOK (kural 1). Siyasi mesaj, kişi/parti YOK. Milli günlerde Türk bayrağı fotoğrafı kullanılabilir (saygılı, temiz kompozisyon).
- Kutlama reels'i: logo entegre, satış/CTA yok; caption sonunda tek satır iletişim olabilir. ANMA günleri (10 Kasım vb.): logo küçük, müzik yok/çok sakin, CTA ve iletişim YOK.
- Fiyat yok. Süre 8-15 sn, 2-3 sahne, seslendirme isteğe bağlı (anmada seslendirme sade veya yok).

| Tarih | Gün | Hesaplar | Not |
|---|---|---|---|
| 24 Kasım | Öğretmenler Günü | 3 hesap | kutlama |
| 3 Aralık | Dünya Engelliler Günü | OSGB, Danışmanlık | farkındalık (erişilebilir işyeri) |
| 1 Ocak | Yeni Yıl | 3 hesap | kutlama — 04.12 v5: 00:01 DEĞİL, 1 Ocak sabah slotunda (post_time "09:05") |
| 1-7 Mart | Deprem Haftası (1 Mart) | Emlak, OSGB | farkındalık (DASK, acil durum planı) |
| 8 Mart | Dünya Kadınlar Günü | 3 hesap | kutlama |
| 9 Mart 2027 (teyit) | Ramazan Bayramı 1. gün | 3 hesap | tebrik, dini sembol yok |
| 12 Mart | İstiklal Marşı'nın Kabulü | 3 hesap | anma/kutlama, sade |
| 18 Mart | Çanakkale Zaferi ve Şehitleri Anma Günü | 3 hesap | ANMA (CTA yok) |
| 23 Nisan | Ulusal Egemenlik ve Çocuk Bayramı | 3 hesap | kutlama |
| 28 Nisan | Dünya İş Sağlığı ve Güvenliği Günü | OSGB (+Danışmanlık ISO 45001) | farkındalık |
| 1 Mayıs | Emek ve Dayanışma Günü | 3 hesap | sade tebrik, siyasi mesaj yok |
| 4-10 Mayıs | İş Sağlığı ve Güvenliği Haftası (4 Mayıs) | OSGB | hafta boyunca 1 farkındalık reels/gün |
| 16 Mayıs 2027 (teyit) | Kurban Bayramı 1. gün | 3 hesap | tebrik, dini sembol/hayvan görseli yok |
| 19 Mayıs | Atatürk'ü Anma, Gençlik ve Spor Bayramı | 3 hesap | kutlama |
| Mayıs 2. pazar | Anneler Günü | 3 hesap | kutlama |
| 5 Haziran | Dünya Çevre Günü | Danışmanlık (ISO 14001), OSGB | farkındalık |
| Haziran 3. pazar | Babalar Günü | 3 hesap | kutlama |
| 15 Temmuz | Demokrasi ve Milli Birlik Günü | 3 hesap | ANMA, sade, siyasi yorum yok |
| 30 Ağustos | Zafer Bayramı | 3 hesap | kutlama |
| 14 Ekim | Dünya Standartlar Günü | Danışmanlık | farkındalık |
| 29 Ekim | Cumhuriyet Bayramı | 3 hesap | kutlama — EN ÖNEMLİ, en premium video |
| 10 Kasım | Atatürk'ü Anma Günü | 3 hesap | ANMA: 00:01 yerine 09:05'te (saygı duruşu saati), CTA/müzik yok |
| Kasım 2. perşembe | Dünya Kalite Günü | Danışmanlık (ISO 9001) | farkındalık |

> 04.12.2026 STRATEJİ v5: Özel gün reels'leri artık 00:01'de paylaşılmaz (12-16 izlenme aldı); o günün sabah slotunda, post_time "09:05" ile paylaşılır ve hesabın günlük 3 reels'inden biri sayılır.
