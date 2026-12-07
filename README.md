# Helin Elveren Fan – GitHub + Codemagic ile Google Play

1. **GitHub:** Yeni bir **herkese açık** depo aç, bu klasörün içindekileri yükle.
2. **Ayar:** `www/index.html` içinde `CONFIG` satırındaki `KULLANICI_ADI/DEPO_ADI` yerine kendi depo adını yaz (örn. `ali/helin-app`).
3. **Fotoğraflar:** `photos/` klasörüne jpg, png veya webp yükle. Uygulama otomatik gösterir, kodu değiştirmen gerekmez.
4. **Kimlik:** `capacitor.config.json` içindeki `appId` değerini kendi paket adınla değiştir (örn. `com.seninadin.helinfan`). Play'e yükledikten sonra değişmez.
5. **Codemagic:** Depoyu bağla, `codemagic.yaml` dosyasını seç. Teams → Code signing identities → Android keystores bölümünde keystore oluştur ve adını `helin_keystore` yap. **Keystore'u yedekle.**
6. **Build:** Başlat. Çıktı olarak `.aab` dosyası iner.
7. **Play Console:** Geliştirici hesabı aç (25 dolar), uygulamayı oluştur, AAB'yi yükle. Kişisel hesaplarda yayından önce kapalı testte en az 12 test kullanıcısı ve 14 gün şartı olabilir, güncel kuralı Play Console'da kontrol et.
8. **Mağaza:** `STORE_LISTING.md` metinlerini kullan. Gizlilik politikası için `PRIVACY.md`'yi GitHub Pages ile yayınlayıp bağlantısını ver.
9. **Hedef API:** Play, yeni uygulamalar için güncel bir hedef API seviyesi ister. Paketler `latest` sürümle kurulur, build'de hata çıkarsa Codemagic günlüğüne bak.

**Uyarı:** Helin Elveren'in adı ve fotoğrafları için yönetiminden yazılı izin al. İzinsiz kullanım Play'de "taklit" veya telif gerekçesiyle ret sebebi olabilir.
