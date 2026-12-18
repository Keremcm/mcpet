# RizeliKebap fikir listesi

Etiketler: [K] kullanıcı fikri, [Y] eklenen fikir. Zorluk: kolay / orta / zor.

## Görünüm
- [K] Orijinal RizeliKebap'a daha yakın çizim: referans görselden renk ve oran çıkar. Henüz araştırılmadı, önce referans lazım.
- [K] (YAPILDI) Gözler nokta değil, dikey düz çizgi (1 piksel genişlik, 2 piksel yükseklik). Kolay.
- [K] (YAPILDI) Dönüş 3B gibi görünsün: yön değişirken ara kareler (yan profil, daralan gövde). 3-4 ara kare. Orta.
- [Y] (YAPILDI) Göz kırpma: arada 2-3 karelik kapanma. Kolay.
- [Y] Yürürken gövde hafif sallanma, kıskaçlar ters fazda. Kolay.
- [Y] Hafif gölge zeminde (yarı saydam elips). Kolay.
- [Y] Mevsim/gün saatine göre aksesuar: gece uyku şapkası, kış atkısı. Kolay.

## Fizik
- [K] (YAPILDI) Sürükle-fırlat: bırakma anındaki fare hızı (son ~100 ms) `vx, vy` olur, yengeç o yönde uçar. Orta.
- [K] (YAPILDI) Yan duvara çarpınca kıskaçla tutunup yavaş kayma (sürtünmeli), sonra tırmanma veya düşme. Orta.
- [Y] Tavana çarpınca kısa süre asılı kalma. Orta.
- [K] (YAPILDI) Fırlatma menzili yarıya indi; duvarda yürüme kaldırıldı, dik tutunup kayma. Yeni kod efekti (süzülen semboller), idea/music/grumpy/faint animasyonları.
- [Y] Hıza göre dönen/şekil değiştiren sprite (hızlı uçarken gerilme). Kolay.
- [Y] Yere sert inişte toz parçacığı. Kolay.
- [Y] Rüzgâr: fare ile imleci hızlı sallayınca yengeç savrulur. Orta.

## Claude Code tepkisi
- [K] (YAPILDI) Cihazda `claude` (Claude Code CLI) süreci çalışırken RizeliKebap oturup minik bir laptopta kod yazar gibi görünür (iki kıskaç klavyede, ekranda akan satırlar). Süreç kapanınca kalkar, kısa bir sevinç animasyonu. Orta.
  - Tespit: Linux'ta `/proc/*/comm` 2 sn'de bir taranır (bağımlılık yok). Windows/macOS için `tasklist`/`ps`, test edilmedi.
  - Not: süreç adı `claude` ya da `node` altında çalışabilir, `/proc/*/cmdline` içinde "claude" aranır. Yanlış eşleşme riski var.
- [Y] Claude işi bitirip beklerken (terminal boşta) RizeliKebap kafasını kaldırır. Zor: terminal durumunu okumak gerekir, ilk sürümde yok.

## Modlar
- [K] (YAPILDI) Animasyonlar alt menüsü, medya çalınca müzik modu (MPRIS), modların birleşmesi (kayıt + katmanlar). Orta.

## Davranış
- [Y] Fare imleci yaklaşınca kaçma / yaklaşınca merak etme (kişilik ayarı).
- [Y] Uzun süre boşta kalınca uyuma, sabah/gece saatine göre uyku olasılığı.
- [Y] Panoya kopyalayınca ya da bildirim gelince tepki. Orta.
- [Y] Pomodoro/zamanlayıcı: sağ tıktan dakika seç, bitince dans eder. Kolay.
- [Y] Yürürken küçük yuvarlak "yemek" parçası bulup yeme. Kolay.
- [Y] Konuşma balonu: rastgele kısa Türkçe mesajlar, kapatılabilir. Orta.
- [Y] Birden fazla RizeliKebap, birbirini görünce selamlama. Orta.

## Ses (isteğe bağlı)
- [Y] Hafif tık sesleri (yürüme, düşme). Varsayılan kapalı.

## Altyapı
- [Y] PNG sprite sheet'e geçiş: kodla çizimin yanında dosyadan yükleme.
- [Y] Ayarlar penceresi (boyut, hız, kişilik, ses).
- [Y] (YAPILDI) Otomatik başlatma: systemd kullanıcı servisi ve autostart `.desktop` (`install.sh`).
- [K] (YAPILDI) Çıkışta veda animasyonu (`bye`), sinyallerde animasyonsuz hızlı çıkış.

## Bilinen açık hatalar (inceleme çıktısı)
Duvarda tam FPS CPU; sağ duvarda 28 px boşluk; zorla geçişte duvarda havada kalma; config doğrulaması yok; fizikte duvar hızı sıfırlanmıyor; sürükleme takılı kalabiliyor.
- [KALDIRILDI] Ultracode modu: mor boya, sarı gözler, yavru RizeliKebap'lar, ölçek +1 (ajan etkinliği veya menüden)
- [KALDIRILDI] Ultracode: sürükleme aurası, yavruların altta toplanması, meteor düşüşü + kahraman inişi, büyüyen efekt penceresi
