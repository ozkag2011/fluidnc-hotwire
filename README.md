# 4 Eksen Sıcak Tel Kesim

ESP32 + FluidNC ile köpük kesme makinesi.

## Durum (2026-12-22)

| İş | Durum |
|---|---|
| FluidNC v4.1.1 (wifi) karta yazıldı | Tamam |
| WebUI 3 (v3.0.11) | Tamam |
| `TuranWIFI` bağlantısı (http://fluidnc.local) | Tamam |
| 4 eksen + sıcak tel `config.yaml` | Taslak, karta yüklendi (donanımsız) |
| Sürücüler, motorlar, ısıtma devresi | Henüz yok |

A ekseninin arayüzde görünmesi için karta `preferences.json` yüklendi.

## Donanım
- ESP32-D0WD-V3, 4 MB flash, CP2102 USB (`/dev/ttyUSB0`)

## Dosyalar
- `config.yaml`: 4 eksen ve sıcak tel ayarı
- `BAGLANTI.md`: pin planı ve sürücüler gelince yapılacaklar
- `SICAK-TEL.md`: tel gücü, G-code, güvenlik
- `seri.py`: seri porttan komut gönderme (kartı resetler)
- `yedek-onceki-flash.bin`: kartın ilk hâlinin yedeği
- `webui2-index.html.gz`: eski arayüz

## Notlar
- Ağ GitHub trafiğini `MEB-CERT-GTP` sertifikasıyla denetliyor. İndirmelerde doğrulama atlandı.
  - FluidNC zip SHA-256: `9012318d5c9f46319a92648b68ad7c2da4d11645280e9d5c4b290740111a31b0`
  - WebUI 3 SHA-256: `f87a05e4bf082d7951efb2d641782a51fabcf3f397226d91f33922ebc375084b`
- `TuranWIFI` şifresiz: ağdaki herkes makineyi kontrol edebilir. Tel ve motorlar bağlanmadan önce ağa şifre koy.

## Kaynaklar
- [FluidNC 4 eksen köpük kesici (JP Gleyzes)](https://hackaday.io/project/199287-fluidnc-4-axis-foam-cutter-controller/details)
- [MM2001 FluidNC dönüşümü](https://hackaday.io/project/195494-mm2001-foam-cutter-retrofit-fluidnc-ready/details)
- [wingcut: kanat için 4 eksen G-code](https://github.com/andres/wingcut)
- [FluidNC](https://github.com/bdring/FluidNC)

## Wire paneli
- Arayüzdeki lazer paneli `wire_yama.py` ile "Wire" paneline çevrildi (`wire-ui/index.html.gz` kartta). Orijinali `webui3/index.html.gz`.
- **Wire heat** kaydırıcısı güç yüzdesi, **Wire ON** teli açar ve açık bırakır, **Stop** kapatır (`M5 S0`).
- Kaydırıcıyı tel açıkken değiştirirsen yeni değer için tekrar **Wire ON** bas.
