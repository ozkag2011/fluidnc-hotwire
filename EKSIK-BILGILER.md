# 4 Eksen Sıcak Tel Kesim Makinesi: Eksik Bilgiler

Merhaba, köpük kesmek için 4 eksenli bir sıcak tel makinesi yapıyoruz. Kontrol kartının yazılımını kurduk. Makineyi çalıştırabilmek için aşağıdaki bilgiler gerekiyor.

**Bildiğin kadarını yaz.** Emin olmadığın yere "bilmiyorum" yaz veya parçanın fotoğrafını (üzerindeki yazı okunacak şekilde) gönder.

## Şu an ne hazır?
- ESP32 kartında FluidNC yazılımı ve web arayüzü çalışıyor.
- 4 eksen tanımlı: sol kule **X** (yatay) ve **Y** (dikey), sağ kule **Z** (yatay) ve **A** (dikey).
- Arayüzde tel ısısını ayarlayan **Wire** paneli var.
- Motor, sürücü ve ısıtma devresi henüz bağlı değil. Pin ve ölçü değerleri geçici.

## 1. Motorlar
| Soru | Neden gerekli? | Cevap |
|---|---|---|
| Kaç motor var, modeli ne? (ör. NEMA 17, etiketteki yazı) | Sürücü seçimi | |
| Motorun akımı kaç amper? | Sürücünün akım ayarı | |
| Adım açısı 1,8° mi? (bir turda 200 adım) | Mesafe hesabı | |

## 2. Sürücüler ve elektronik
| Soru | Neden gerekli? | Cevap |
|---|---|---|
| Hangi sürücü alınacak veya elde var? (A4988, DRV8825, TMC2209, TB6600) | Bağlantı ve akım | |
| Hazır bir CNC kartı mı olacak, kendi devremiz mi? | Pin numaraları | |
| Mikro adım kaç olacak? (ör. 1/16) | Mesafe hesabı | |
| Motor güç kaynağı kaç volt, kaç amper? | Sürücü uyumu | |
| ESP32 kartının üzerindeki modülde ne yazıyor? (WROOM / WROVER) | WROVER'da bazı pinler kullanılamaz | |

## 3. Mekanik
| Soru | Neden gerekli? | Cevap |
|---|---|---|
| Hareket vidalı mil ile mi, kayış ile mi? | Mesafe hesabı | |
| Vidalı milse: bir turda kaç mm gidiyor? Kayışsa: kayış tipi ve kasnak diş sayısı? | Mesafe hesabı | |
| Yatay kesim alanı kaç mm? | Eksen sınırı | |
| Dikey kesim alanı kaç mm? | Eksen sınırı | |
| İki kule arasındaki mesafe kaç mm? | Konik parça (kanat) hesabı | |

## 4. Sıcak tel
| Soru | Neden gerekli? | Cevap |
|---|---|---|
| Tel cinsi (nikrom, kantal...) ve çapı? | Güç hesabı | |
| Telin boyu kaç mm? | Güç hesabı | |
| Tel için güç kaynağı kaç volt, kaç amper? | Teli koparmadan ısıtmak | |
| MOSFET modülü var mı, modeli ne? | ESP32 teli doğrudan süremez | |
| Isıyı arayüzden mi ayarlayacağız, elle mi? | Devre tasarımı | |

## 5. Limit switch ve güvenlik
| Soru | Neden gerekli? | Cevap |
|---|---|---|
| Limit switch olacak mı, kaç tane? | Başlangıç noktasını otomatik bulma | |
| Acil durdurma butonu olacak mı? | Motor ve tel gücünü kesmek | |
| Duman için havalandırma var mı? | Köpük dumanı zararlı | |

## 6. Kullanım
| Soru | Neden gerekli? | Cevap |
|---|---|---|
| Ne keseceğiz? (kanat, harf, düz parça...) | Yazılım seçimi | |
| Hangi köpük? (EPS, XPS) **PVC kesilmez.** | Isı ve hız ayarı | |
| Kesim dosyasını hangi programla hazırlayacağız? | Eksen adlarının uyumu | |
| Makine hangi Wi-Fi ağında kullanılacak? Ağ şifreli mi? | Şifresiz ağda herkes makineyi yönetebilir. Şifreyi bu dosyaya yazmayın. | |

## En acil 4 bilgi
1. Sürücü modeli veya CNC kartı
2. Motor modeli
3. Vidalı mil veya kayış ölçüsü
4. Tel cinsi, çapı, boyu ve güç kaynağı
