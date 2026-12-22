# Sıcak tel projesi

4 eksen sıcak tel köpük kesme makinesi: ESP32 + FluidNC v4.1.1 + WebUI 3. Kullanıcıyla Türkçe konuş. Bu klasör projenin çalışma alanıdır; projeyle ilgili tüm dosyalar buraya konur.

Önce `README.md` dosyasını oku. Ayrıntılar: `BAGLANTI.md`, `SICAK-TEL.md`, `EKSIK-BILGILER.md`.

- Kart: `/dev/ttyUSB0`, ağda http://fluidnc.local
- Karta dosya yükleme: `POST http://fluidnc.local/files` (yer dar: büyük dosyayı önce sil)
- `seri.py` kartı resetler: `./venv/bin/python seri.py '$I'`
- Wire arayüzü `wire_yama.py` ile üretilir; `webui3/` orijinal, `wire-ui/` yamalı
- Sürücü ve motorlar henüz yok; pinler ve `steps_per_mm` geçici
- `yedek-onceki-flash.bin` silinmez
