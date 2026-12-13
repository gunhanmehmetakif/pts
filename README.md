# Personel Takip Sistemi (pts)

RFID kartla giriş-çıkış yapan personelin kayıtlarını cihazdan çekip bilgisayarda tablo, mesai ücreti ve Excel çıktısına çeviren masaüstü programı.

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB) ![Tkinter](https://img.shields.io/badge/Tkinter-GUI-blue) ![ESP32](https://img.shields.io/badge/ESP32-v1%20cihaz-lightgrey) ![Lisans MIT](https://img.shields.io/badge/Lisans-MIT-green)

![Personel Takip Sistemi](docs/vitrin/kapak.jpg)

> Bu program artık kullanılmıyor (2025, v1 dönemi). Arşiv ve portföy amacıyla yayında. Program ekran görüntülerindeki kişiler, kartlar ve ücretler tamamen sahtedir.

## Bağlı cihaz (v1)

Program, duvara asılan ESP32 + RFID okuyucu + 2x16 LCD'li kart cihazıyla çalışır. Cihaz kartı okur, ekranda karşılar, giriş-çıkışı günlük dosyaya yazar; bu program o dosyaları Wi-Fi üzerinden çeker.

<p align="center"><img src="docs/v1/v1-cihaz.gif" width="300" alt="v1 cihaz: kart okutma, hoş geldiniz, güle güle"></p>

Cihaz yazılımı: [personel-takip-sistemi, v1 (`pts.ino`)](https://github.com/gunhanmehmetakif/personel-takip-sistemi/blob/c0537ff828dd0e74c9de4f16db32b1535ffb8f05/pts.ino)

## Ne işe yarar

Personel kartını cihaza okutur, cihaz giriş-çıkış saatini kaydeder. Yönetici bilgisayarda programı açınca kayıtlar cihazdan otomatik çekilir. Günlük ve aylık tablolarda çalışma süresi, mesai süresi ve mesai kazancı görünür. Unutulan çıkışlar elle düzeltilir, tablolar Excel olarak kaydedilir.

## Özellikler

- Açılışta cihazın IP adresini dener; erişilemezse adres sorar ve `kayıtlar/esp32_ip.txt` dosyasına kaydeder
- Cihazdaki günlük kayıt dosyalarından yalnızca eksik günleri indirir
- Takvimde kayıt olan günler işaretlenir; güne tıklayınca günlük tablo açılır
- Günlük tabloda giriş/çıkış saatleri, çalışma süresi, mesai süresi (10 saat üzeri) ve mesai kazancı; gelmeyenler kırmızı satır
- Çıkışı eksik kayıtlar "Çıkış Yok" ve "?" ile gösterilir
- Personele çift tıklayınca aylık tablo (ay seçimi, gün gün)
- Düzenleme modu: giriş/çıkış saatlerini değiştirme; düzeltmeler `duzenlenmis_yoklama.txt` dosyasına yazılır, cihaz kayıtları değişmez
- Personel başına mesai ücreti tanımlama
- Personel ekleme/silme ve listeyi cihaza gönderme
- Günlük ve aylık tabloyu Excel (.xlsx) olarak indirme

## Kullanım akışı

1. Personel kartını cihaza okutur; cihaz saati kaydeder.
2. Yönetici bilgisayarda programı açar; yeni günlerin kayıtları cihazdan çekilir.
3. Takvimden gün seçilir, günlük tablo görülür. Personele çift tıklanınca aylık tablo açılır.
4. Çıkışı unutulan kayıt "Düzenleme Modu" ile düzeltilir.
5. "Mesai Ücreti Tanımla" ile saat ücretleri girilir; kazançlar buna göre hesaplanır.
6. "Excel Olarak İndir" ile tablo kaydedilir.

## Ekran görüntüleri

### Unutulan çıkışı düzeltme
![Düzeltme](docs/vitrin/duzeltme.jpg)

### Personel ekleme
![Personel ekle](docs/vitrin/personel-ekle.jpg)

<details>
<summary>Ham ekran görüntüleri</summary>

Ham görüntüler [docs/screenshots](docs/screenshots) klasöründe.
</details>

## Teknolojiler

- Python, Tkinter
- tkcalendar, requests, openpyxl, Pillow

## Kurulum

Gereksinim: Python 3.9 veya üzeri (3.14 ile denendi), Tkinter'li kurulum, Windows.

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Program çalışma klasöründeki `kayıtlar/` dizinini kullanır; komutları repo kökünden çalıştır. Cihaz adresi `kayıtlar/esp32_ip.txt` içindedir (`ip:port`).

## Cihaz olmadan dene

Repodaki `kayıtlar/` klasörü sahte personel ve Şubat-Mart 2025 kayıtlarıyla gelir. Cihazı taklit eden küçük sunucuyla programı donanımsız açabilirsin:

```bash
python demo/sahte_cihaz.py   # 127.0.0.1:5000
python main.py               # ikinci terminalde
```

`esp32_ip.txt` varsayılan olarak `127.0.0.1:5000` gösterir. Not: personel ekleme/silme ve mesai ücreti kaydetme `kayıtlar/` dosyalarını değiştirir.

## Sürümler / ilgili projeler

<table>
<tr>
<td width="360"><a href="https://github.com/gunhanmehmetakif/personel-takip-sistemi"><img src="https://raw.githubusercontent.com/gunhanmehmetakif/personel-takip-sistemi/main/docs/vitrin/kapak.jpg" width="340" alt="personel-takip-sistemi"></a></td>
<td><b><a href="https://github.com/gunhanmehmetakif/personel-takip-sistemi">personel-takip-sistemi</a></b><br>Cihaz yazılımı, v1'den v5'e. Bu program v1 (<a href="https://github.com/gunhanmehmetakif/personel-takip-sistemi/tree/v1">etiket v1</a>) ile HTTP üzerinden konuşur (<code>/dosya_listesi</code>, <code>/dosya_icerik</code>, <code>/personeller</code>, <code>/upload</code>). v2'de cihaz kendi web paneline geçti ve bu programa gerek kalmadı.</td>
</tr>
</table>

## Proje yapısı

- `main.py`: giriş noktası (açılış ekranı, cihaz adresi, ana pencere)
- `gui.py`: ana arayüz, tablolar, Excel çıktısı
- `data_processing.py`: kayıt indirme ve süre/mesai hesabı
- `edit_mode.py`: düzenleme paneli
- `esp32.py`, `utils.py`, `splash_screen.py`: cihaz bağlantısı, dosya işlemleri, açılış ekranı
- `demo/sahte_cihaz.py`: cihaz taklidi
- `kayıtlar/`: örnek veri

## Lisans

MIT, bkz. [LICENSE](LICENSE).
