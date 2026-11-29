---
name: tepe-video-uretimi
description: Tepe Grup (Tepe Danışmanlık, Tepe OSGB, Tepe Real Estate) için Instagram Reels / YouTube Shorts / YouTube videosu üretirken kullan. Ücretsiz GitHub Actions render hattı (nexumix/reels, tools/gh_render.py), Google TTS seslendirme, Orshot ücretsiz stok foto/müzik, marka değerleri, kesin içerik kuralları ve paylaşım akışı. "Video hazırla", "reels üret", "YouTube içeriği", "shorts" isteklerinde yükle.
---

# Tepe Grup video üretim hattı (v4 — ücretsiz GitHub render)

Güncel kurallar ve geçmiş için her zaman önce repodaki dosyaları oku:
`tools/strateji.md` (tam strateji, kullanıcı kararları) ve `log.md` (paylaşılanlar, ÖĞRENİLENLER, YARIN PLANI). Bu skill özet tarif; çelişkide strateji.md güncel olandır.

## Kurulum
- Repo: `nexumix/reels` (GitHub MCP araçları; gerekiyorsa add_repo ile push erişimi). Klon: `git clone --depth 1 https://github.com/nexumix/reels /home/claude/reels-repo`
- Commit kimliği repoda hazır; commit mesajı sonuna oturumun attribution satırlarını ekle.

## Hat (her video)
1. **Konu + metin**: 5 sahne (hook → ne oldu/sorun → kimi etkiler → ne yapmalı → CTA). Detaylı/seri konularda 6-8 sahne olabilir (madde madde: "1 · …", "2 · …"). Sahne başına: başlık ≤6 kelime, 3-4 kısa satır; seslendirme sahne başı ≤2 cümle.
2. **Foto**: Orshot SADECE ücretsiz kısım: `orshot_search_stock_media` (provider unsplash, orientation vertical; YouTube yatay için horizontal) → `orshot_use_stock_media(ref)` → URL. URL'de `w=1080`→`w=1600`, ixid/ixlib parametrelerini at: `https://images.unsplash.com/photo-<ID>?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&q=85&w=1600`.
   - Tekrar kontrolü: `grep -l <photo-ID> jobs/*.json; grep -c <ID> log.md` → kullanılmışsa değiştir.
   - YASAK: dini yapı (cami/kilise/kubbe silueti), yakın yüz, başörtülü/dini çağrışım, marka logosu/tabela/firma yazısı (iş kıyafeti göğüs logosu, vinç kabini, konteyner), trader/borsa ekranı, yılbaşı süsü, içki, "Testeur de CBD" fotoları, KKD'siz/emniyetsiz işçi (OSGB).
   - Orshot tag'lerine güvenme; parlak/kalabalık fotoda başlığı vurgu rengi değil BEYAZ yaz. Hook fotosu aydınlık ve dramatik olsun.
3. **Job JSON** → `jobs/YYYY-MM-DD_<slot>_<hesap>.json` (birden fazla job TEK commit). Sonra push.
4. **Render**: push `jobs/**.json` → GitHub Actions "Render reels" (`.github/workflows/render.yml`) otomatik; ~5-8 dk. Bekle: github MCP `actions_list` (list_workflow_runs, resource_id render.yml) veya `sleep` + `git pull`. Bot commit'i: "Render reels [skip ci]" → bu commit'in SHA'sı paylaşım URL'sidir. Önceki render bitmeden düzeltme push'u ATMA (rebase çakışması). Tek job yeniden: workflow_dispatch input `job=jobs/x.json`.
5. **Kontrol**: `ffprobe` süre, `ffmpeg -af volumedetect` (mean -14..-18 dB), her sahneden kare çıkarıp Read ile bak (yazı taşması, okunurluk, fiyat yok, foto sorunu). Sorun → job düzelt, push, yeniden render.
6. **Paylaşım (Instagram)**: Windsor `execute_action` connector `instagram`, action `create_video_post`, params `{video_url: "https://raw.githubusercontent.com/nexumix/reels/<RENDER_SHA>/out/...mp4", share_to_feed: true, caption}`. Hata → 1 kez tekrar. `collaborators` desteklenmiyor → user_tags. Hesaplar: tepe.danismanlik=17841422492026050, tepeosgb=17841467830558877, teperealestate=17841434738912260.
7. **Kayıt**: `log.md` tablosuna satır (tarih | slot | hesap | dil | konu+kaynak+ses+SHA | hook | media id) + ÖĞRENİLENLER notu (render SHA, süre, dB, elenen fotolar). Push.

## Job JSON şeması (tools/gh_render.py)
```json
{
 "out": "out/2026-11-29/gundem_tepeosgb.mp4",
 "scrim": "#08295A", "transition": 1.0,
 "logo": {"src": "tools/logos/osgb.png", "x": 64, "y": 84, "w": 230, "end_w": 440, "end_y": 330},
 "music": {"src": "https://cdn.orshot.com/library/music/<id>.m4a", "volume": 0.15},
 "tts": {"lang": "tr-TR", "gender": "MALE", "voice": "tr-TR-Chirp3-HD-Achird", "rate": 1.08,
         "lines": ["sahne 1 konuşma", "..."], "say": {"KISALTMA": "okunuş"}},
 "scenes": [{"photo": "<url>", "dur": 7, "fit": "cover", "elements": [
   {"text": "NE OLDU?", "x": 96, "y": 820, "w": 900, "size": 32, "font": "bold", "color": "#08295A", "at": 0.3, "pill": "#F28C0F", "pad": [24, 12]},
   {"text": "Başlık", "x": 72, "y": "auto", "w": 936, "size": 96, "font": "head", "color": "#FFFFFF", "at": 0.5, "anim": "up"},
   {"text": "Satır", "x": 96, "y": "auto", "w": 900, "size": 44, "font": "semi", "color": "#FFFFFF", "at": 1.6, "pill": "#F28C0F40", "pad": [26, 14], "radius": 18}
 ]}]
}
```
- İlk elemanın `y`'si SAYI olmalı ("auto" hata verir); sonrakiler "auto" = üsttekinin altına.
- font: head (Schibsted Grotesk 800) | bold | semi | body (Lato). anim: up | fade | none. pill rengi #RRGGBBAA olabilir.
- Hook sahnesi: pill y≈940-980 + başlık size ~100, at 0.0, anim fade. Diğer sahneler pill y 780-820. CTA sahnesi metni y ≥ 780 (kapanış logosu end_y 330 ile çakışmasın).
- `tts.lines` sayısı = sahne sayısı. Render sesleri üretir, sahne sürelerini sese göre uzatır, loudnorm I=-14 yapar. `rate`: genel 1.08; OSGB yangın serisi ve detaylı anlatımda 0.95 (kullanıcı "yavaşlat" dedi). Telefon numaralarını okuma: "Numaralarımız ekranda."
- Telaffuz sözlüğü tools/tts_google.py'de (NACE→Nase, DASK, KOSGEB, TÜİK, İSG→"i se ge", OSGB→"o se ge be"); yeni kısaltma için `say`.
- `"fit": "cover"` her sahnede (dikey fotolar bulanık moda düşmesin).
- Motion graphics alternatifi: `{"script": "tools/anim_osgb_risk.py", "out", "voice", "music"}`.
- Çözünürlük gh_render.py'de sabit 1080x1920 (W,H). **YouTube yatay (1920x1080) için** gh_render.py'ye job'dan `"size": [1920,1080]` okuyan destek eklenmeli (W,H global; scrim/eleman x-w değerleri yatay düzene göre) — ilk YouTube yatay işinde bunu yap, test render al, bu skill'i güncelle.

## Marka değerleri
| Hesap | scrim/koyu | vurgu | satır pill | logo (w / end_w) | ses (Google Chirp3-HD) | müzik |
|---|---|---|---|---|---|---|
| Tepe Real Estate | #010923 | altın #E3B33F | #E3B33F38 | tools/logos/realestate.png (190/380) | tr-TR-Chirp3-HD-Achernar FEMALE | cdn.orshot.com/library/music/e775bb75-6a4f-45ba-b7cd-59ddd62e6f85.m4a |
| Tepe OSGB | #08295A | turuncu #F28C0F | #F28C0F40 | tools/logos/osgb.png (230/440) | tr-TR-Chirp3-HD-Achird MALE | cdn.orshot.com/library/music/cf166bed-0030-451e-bc35-3660e24a92c0.m4a |
| Tepe Danışmanlık | #08295A | turuncu #F28C0F | #F28C0F40 | tools/logos/danismanlik.png (300/560) | tr-TR-Chirp3-HD-Charon MALE | cdn.orshot.com/library/music/bc6720a7-d15c-4800-9743-100aca812a13.m4a |
Logo entegre (kutusuz), sadece tools/logos; yeni logo YOK.

## İletişim (CTA sahnesi + caption)
- Danışmanlık & OSGB: Ara 0216 434 83 73 · 0850 305 40 19 · WhatsApp 0532 138 51 54 · info@tepedanismanlik.com.tr / info@tepeosgb.com
- Real Estate: 0533 192 83 73 · 0850 305 40 19
- "Profildeki WhatsApp butonuna dokun" + "Yorumlara “ANAHTAR” yaz, sana dönelim".

## KESİN KURALLAR (ihlal = paylaşma)
1. Ahlaksız, siyasi, ırkçı, dini, tartışmalı içerik yok (parti/kişi, dini yapı fotoğrafı yok).
2. FİYAT YOK: TL/USD/EUR tutar, ücret, kredi/hibe limiti yazılmaz/söylenmez. Sadece resmî istatistik ORANLARI kaynakla (ör. TÜİK kira artış oranı, yönetmelikteki %10/%20).
3. Her içerik telefon/WhatsApp/e-posta ile iletişime yönlendirir. TEK İSTİSNA iş kazası anma videosu: logo yok, iletişim yok, isim/şirket/suçlama yok, başsağlığı + genel önlemler, müzik 0.10.
4. Dil: yalnız Türkçe ve İngilizce (28.11'den beri İngilizce de durduruldu → Türkçe).
5. Uydurma bilgi/istatistik/referans/"garanti" yok. Haber: WebSearch + resmî kaynak (Resmî Gazete, TÜİK, ÇSGB/İSGGM, KOSGEB, Bakanlıklar, AA); haber yılını teyit et. Caption'a "Kaynak: …". Hukuki konuda kesin hüküm verme ("detay için bizi arayın").
6. Ses: konuşma ~-14 LUFS, müzik 0.15 (konuşmayı bastırmasın).

## YouTube notları
- Windsor youtube connector'ında VİDEO YÜKLEME YOK (yalnız yorum yanıtı, başlık/açıklama, playlist, analiz). YouTube'a yükleme için: kullanıcı elle yükler (render linki/MP4 verilir) veya video yükleyebilen bir YouTube bağlayıcısı aranır (SearchMcpRegistry) — ilk YouTube işinde bunu netleştir.
- Shorts: aynı dikey hat (≤60 sn önerilir; uzun detay videolar Shorts'a sığmaz).
- Uzun video (yatay): yukarıdaki 1920x1080 desteği + daha fazla sahne, bölüm başlıkları; başlık/açıklamada SEO kelimesi, kaynak, iletişim, 3-5 hashtag.
- Tutan konular (log.md ÖĞRENİLENLER): OSGB sektör sorusu serisi (diş kliniği, kuaför), Yeni Bina Yangın Yönetmeliği serisi (yürürlük 1.1.2028, mevcut binalara 1.1.2029); emlak "evimi satmak istiyorum" serisi; danışmanlık para/teşvik/destek konuları.
