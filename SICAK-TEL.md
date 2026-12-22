# Sıcak tel

## Lazerden farkı
- FluidNC'de `Laser` yerine `PWM` spindle kullanılır. Lazer modu gücü hıza göre kısar (M4); tel için sabit güç gerekir.
- `M3 S350` teli %35 güçte açar, `M5` kapatır. `M4` kullanma.
- Isınma beklemesi `spinup_ms: 8000` (tam güce çıkış için; daha düşük güçte orantılı kısalır).

## Devre
ESP32 teli doğrudan süremez. GPIO23 → MOSFET sürücü modülü (3,3 V ile tam açılan) → nikrom tel → ayrı güç kaynağı. GND ortak olmalı. Güç kaynağı tarafına sigorta ve fiziksel kesme anahtarı koy.

## Güç ayarı
Güç tel boyu, çapı ve kaynağa bağlıdır. `S150` ile başla, 50'şer artır. Tel köpüğe değmeden kızarıyorsa fazladır. (Örnek: bir açık kaynak projede 1 m, 0,3 mm nikrom için XPS'te S350.)

## G-code
- Hep `G21` (mm) kullan.
- X/Y sol kule, Z/A sağ kule.
- İki kule farklı profil kesiyorsa (konik kanat) `G93` ters zaman beslemesi kullan.
- CAM programı X Y U V üretiyorsa U→Z, V→A çevir.

Deneme (iki kule birlikte 50 mm kare):

```gcode
G21 G91
M3 S250
G1 X50 Z50 F200
G1 Y50 A50
G1 X-50 Z-50
G1 Y-50 A-50
M5
G90
```

## Güvenlik
- Tel sıcakken başından ayrılma; köpük tutuşabilir.
- Havalandır. EPS/XPS dumanı zararlıdır, PVC asla kesme.
- Yazılım kapatmasına güvenme: acil durumda gücü kesen anahtar şart.
