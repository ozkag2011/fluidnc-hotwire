# Bağlantı planı (geçici)

Sürücüler henüz yok. Pinler ESP32 DevKit için önerilmiştir; sürücü kartı seçilirse ona göre değişir.

| Eksen | Kule / yön | STEP | DIR |
|---|---|---|---|
| X | sol, yatay | GPIO26 | GPIO27 |
| Y | sol, dikey | GPIO25 | GPIO33 |
| Z | sağ, yatay | GPIO17 | GPIO16 |
| A | sağ, dikey | GPIO19 | GPIO18 |

- Ortak EN: GPIO13
- Tel PWM: GPIO23
- Limit switch (ileride): GPIO34, 35, 36, 39. Bu pinlerde dahili pull-up yoktur, dışarıdan direnç gerekir.
- WROVER modülde GPIO16/17 kullanılamaz. Kartın modül yazısını kontrol et.

## steps_per_mm

`(motor adımı × mikro adım) / bir turda alınan yol (mm)`

| Sistem (200 adımlı motor, 1/16) | Değer |
|---|---|
| T8 vidalı mil, 8 mm/tur (taslaktaki) | 400 |
| T8 vidalı mil, 2 mm/tur | 1600 |
| M8 düz dişli çubuk, 1,25 mm/tur | 2560 |
| GT2 kayış, 20 diş kasnak | 80 |

## Sürücüler gelince
1. Sürücü akımını motora göre ayarla.
2. `steps_per_mm`, eksen boyu ve hızları düzelt.
3. `config.yaml` dosyasını karta yükle ve kartı yeniden başlat.
4. Tel bağlı değilken her ekseni 10 mm oynat; yönü ters olan `direction_pin` sonuna `:low` ekle, mesafeyi ölç.
5. Teli en son bağla.
