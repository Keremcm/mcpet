# RizeliKebap

Masaüstünde gezinen turuncu piksel-art yengeç (Claude Code maskotu). Tüm görüntü kodla çizilir, resim dosyası yoktur.

## Kurulum
Önce kaynaktan çalıştırmak için: `pip install -r requirements.txt` (Python 3.11+ ve PyQt6; `pytest` yalnızca testler için).

Komut olarak kurmak için (`rizelikebap` komutu `~/.local/bin` altına gelir):
```
pipx install .            # önerilen
python3 -m pip install --user .
```
Ya da hepsini yapan betik:
```
./install.sh              # pipx (yoksa pip --user) + systemd kullanıcı birimi + daemon-reload
```
Bayraklar: `--no-service` (birimi kurma), `--autostart-only` (birim yerine XDG autostart `.desktop` kopyala), `--dry-run` (yalnızca yapılacakları yazdır), `--enable` (ayrıca `systemctl --user enable --now rizelikebap` çalıştırır; verilmezse etkinleştirilmez).

Arka plan servisi:
```
systemctl --user enable --now rizelikebap     # başlat ve oturum açılışında otomatik başlat
systemctl --user status rizelikebap           # durum
journalctl --user -u rizelikebap -f           # günlükler
systemctl --user stop rizelikebap             # durdur
systemctl --user disable --now rizelikebap    # otomatik başlatmayı kapat
```
Menüden "Çıkış" ile çıkınca RizeliKebap veda animasyonu oynar ve süreç 0 koduyla biter, bu yüzden servis `Restart=on-failure` olsa da yeniden başlamaz. SIGTERM/SIGINT/SIGHUP animasyonsuz hemen çıkar (`systemctl stop` gecikmez).

Autostart yedeği: servis kullanmak istemezseniz `./install.sh --autostart-only` `.desktop` dosyasını `~/.config/autostart` altına koyar.

Ortam uyarısı (KDE/Wayland): servis grafik oturumunun değişkenlerini görmezse pencere açılmaz. `systemctl --user show-environment` çıktısında `DISPLAY`/`WAYLAND_DISPLAY` yoksa (`install.sh` bunu uyarır) şunu çalıştırın:
```
systemctl --user import-environment DISPLAY WAYLAND_DISPLAY XDG_SESSION_TYPE
```
Kaldırma: `./uninstall.sh` (servisi durdurur/kapatır, birimi ya da `.desktop` dosyasını siler, pipx/pip paketini kaldırır; `--dry-run` destekler).

Windows: `packaging\windows\build.bat` (Windows makinede çalışır) `dist\RizeliKebap\RizeliKebap.exe` üretir; klasörü zipleyip gönder. Başlangıçta açma, kayıt defteri `Run` anahtarıyla yapılır. macOS için paketleme yok.

## Çalıştırma
```
python main.py
```
Testler: `QT_QPA_PLATFORM=offscreen pytest`

## Kullanım
- Fare üstünde gözler imleci takip eder.
- Tıklama: zıplar. Çift tıklama: dans eder ya da uykuya geçer (uyuyorsa uyanır).
- Basılı tutup sürükleme: yengeç sarkar; bırakınca fare hızıyla fırlar (son ~100 ms), fırlatma menzili kısıtlıdır. Duvara çarparsa dik durup tek kıskaçla duvara tutunur, yavaşça kayar, sonra düşer (duvarda yürümez/tırmanmaz).
- Yön değiştirirken yan profile dönen kısa bir animasyon oynar; gözler dikey çizgidir ve arada kırpılır.
- Sağ tık menüsü (ve tepsi simgesi): Uyut, Yürüt, Hızı değiştir (0.5/1/2), Animasyonlar, Modlar, Çıkış.
- "Animasyonlar" alt menüsü rastgele (nadir) animasyonları isteğe bağlı tetikler: react, dance, idea, music, grumpy, faint, cheer, sit, sleep.
- "Modlar" alt menüsünde her mod için işaretli kutu vardır (işaretli = otomatik algılama açık, varsayılan açık). İşareti kaldırmak modu hemen kapatır.
- Yürürken ekran kenarına gelirse geri döner.
- Yeni animasyonlar: fikir (ampul), müzik (kulaklık, kapalı gözler), huysuz (kaşlar çatık), bayılma (X gözler, yıldızlar; sert düşüşten sonra). Sevinç animasyonunda turuncu artı parıltısı vardır. Boştayken rastgele fikir/müzik/huysuz oynar.
- Saydam piksellere tıklama alttaki pencereye geçer.

## Claude Code tepkisi
Cihazda Claude Code CLI süreci çalışırken RizeliKebap yere inip oturup kıskaçlarıyla sırayla tıklar, başının üstünde <, /, >, {, }, ; kod sembolleri süzülür (laptop yok); süreç kapanınca kısa bir sevinç animasyonu oynar. Sağ tık menüsünde Modlar > code ile kapatılır.
- Süreç her 2 sn'de taranır (Linux'ta `/proc/*/cmdline`, tarama ~2 ms).
- Eşleşme: `argv[0]` adı `claude`, ya da komut satırında `claude-code` / `@anthropic-ai/claude-code` yol bileşeni. Yanlış eşleşme olabilir (adı `claude` olan başka bir program, bu yolu içeren başka bir araç); süreç çalışıyorken terminalin boşta olup olmadığı anlaşılmaz.
- Windows (`tasklist`) ve macOS (`ps`) yolları test edilmedi.
- Yengeç havadaysa kod yazma, yere inince başlar.

## Modlar
Mod = bir algılayıcı + isteğe bağlı bir poz + bir katman çizimi. `rizelikebap/modes.py` içindeki `MODES` kaydı: `code` (Claude Code çalışıyor, oturup yazma pozu, öncelik 20, bitince sevinç) ve `music` (cihazda medya oynuyor, poz yok, öncelik 10). Pencere her 2 sn'de algılayıcıları çalıştırır.
- Modlar birleşir: aynı anda `code` + `music` aktifse oturup yazma pozu + kulaklık + mutlu gözler + semboller + notalar birlikte çizilir. Poz en yüksek öncelikli mod pozundan gelir; katmanlar öncelik sırasıyla üst üste çizilir (birleşik durum yok, her mod bir katmandır).
- Yalnızca `music` aktifken yengeç serbestçe gezer (poz yok), ama kulaklık ve notalar çizilir.
- Yeni mod eklemek (3 adım): 1) `watch.py` içine `bool` döndüren algılayıcı, 2) `modes.py` `MODES` içine `Mode(...)` kaydı, 3) `sprite.py` `OVERLAYS` içine mod adıyla bir katman fonksiyonu.
- Medya/müzik algılama kaldırıldı; program sesle hiç ilgilenmez.

## Ayar
`~/.config/rizelikebap/config.json` (ya da Qt `AppConfigLocation`):
```json
{"scale": 4, "speed": 1.0, "fps": 60, "idle_fps": 20}
```
`idle_fps`, yengeç dururken/uyurken/otururken kullanılır.

## Platform

### Wayland ve XWayland
Wayland'da istemci pencereyi kendi koordinatına koyamaz ve "hep üstte" garantisi yoktur. RizeliKebap sürekli kendi konumunu değiştirdiği için `prepare_env()` Wayland oturumunda (`QT_QPA_PLATFORM` ayarlı değilse) `xcb`'yi seçer, yani XWayland kullanılır. LayerShellQt ve KWin betiği yaklaşımları denenmedi.

### Görev çubuğu
`Qt.Tool` bayrağı X11'de pencereyi görev çubuğundan gizlemek için yeterli kabul edildi (gerçek bir panelde ayrıca doğrulanmadı).

### Panel durumları (`work_area` = `screen.availableGeometry()`)
| Durum | Davranış | Test |
|---|---|---|
| Altta panel | Zemin panelin üstü olur | Doğrulanmadı |
| Üstte panel | Tavan panelin altı olur | Doğrulanmadı |
| Yanda panel | Duvarlar panelin kenarına kayar | Doğrulanmadı |
| Yüzen panel | Compositor'a bağlı; çoğu masaüstü alanı ayırmaz, bu durumda panelin üstünden geçer | Doğrulanmadı |
| Otomatik gizlenen panel | Alan ayrılmaz, tam ekran kullanılır | Doğrulanmadı |

Sadece offscreen ekranda `availableGeometry` ile alan hesabı test edildi. Windows ve macOS dalları yalnızca `availableGeometry`'ye dayanır ve test edilmedi.

### Çoklu monitör
`screen_at((x, y))` noktanın altındaki ekranı döndürür (yoksa birincil ekran); `work_area(screen, point=(x, y))` o ekranın çalışma alanını verir.

### KWin pencere kuralı örneği
Pencere "hep üstte" kalmazsa `~/.config/kwinrulesrc` içine:
```ini
[1]
Description=RizeliKebap
wmclass=python3
wmclassmatch=1
above=true
aboverule=2
skiptaskbar=true
skiptaskbarrule=2
```
`[General]` bölümündeki `count` ve `rules` değerlerinin buna göre güncellenmesi gerekir (örnek, test edilmedi).

## Bilinen sınırlar
- Panel durumlarının hiçbiri gerçek masaüstünde doğrulanmadı (yukarıdaki tablo).
- Windows ve macOS gerçek makinede test edilmedi (Windows paketi ve kayıt defteri girişi yalnızca birim testle doğrulandı).
- Wayland'da yalnızca XWayland üzerinden çalışır; yerel Wayland desteklenmez.
- Çok monitörde pencere, merkezinin bulunduğu ekranın çalışma alanını kullanır; ekranlar arası geçiş yalnızca sürükleyerek olur.
