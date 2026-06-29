# Web Scraper Project

Proyek ini adalah sebuah aplikasi Web Scraper berbasis command-line (CLI) yang dibangun dengan Python, dirancang khusus untuk pembelajaran sekaligus portfolio. Aplikasi ini mengikuti prinsip-prinsip arsitektur perangkat lunak yang bersih (*Clean Architecture*) dan dilengkapi fitur-fitur tangguh untuk web scraping.

## Fitur Utama

- **HTTP Requests:** Mengambil halaman web secara efisien.
- **HTML Parsing:** Mengekstrak data spesifik berdasarkan CSS Selector.
- **Rate Limiting:** Menghindari pemblokiran IP dengan menambahkan jeda (delay) acak antar request.
- **Retry Mechanism:** Mengulang request secara otomatis (dengan *exponential backoff*) jika terjadi kegagalan jaringan atau limit request (HTTP 429).
- **Robots.txt Compliance:** Mematuhi aturan yang ditetapkan di `robots.txt` sebelum melakukan scraping.
- **Data Export:** Menyimpan hasil ekstraksi ke format CSV atau JSON.
- **Logging & Error Handling:** Seluruh log disimpan dalam direktori `logs/` serta ditampilkan di terminal.
- **Database History:** Mencatat riwayat sukses/gagal scraping menggunakan SQLite.

## Struktur Direktori

```text
web-scraper/
├── config/              # Pengaturan (settings.py) & Logging (logger.py)
├── database/            # Manajer SQLite (db_manager.py)
├── docs/                # Dokumentasi arsitektur
├── logs/                # File log aktivitas
├── models/              # Struktur data/domain (Pydantic / Dataclasses)
├── services/            # Logika utama (Scraper, Parser, RobotChecker)
├── src/                 # Titik masuk aplikasi (main.py)
├── tests/               # Unit testing (pytest)
├── utils/               # Fungsi bantuan (Rate Limiter, Exporter)
├── .env                 # Environment variables
├── README.md            # Dokumentasi ini
└── requirements.txt     # Daftar pustaka eksternal Python
```

## Prasyarat

Pastikan Anda memiliki:
- Python versi 3.9 atau lebih baru.
- `pip` (Python package installer).

## Cara Instalasi

1. **Clone repository ini** (atau letakkan dalam folder `web-scraper`).
2. **Buat Virtual Environment (Opsional namun disarankan):**
   ```bash
   python -m venv venv
   # Di Windows:
   venv\Scripts\activate
   # Di Linux/Mac:
   source venv/bin/activate
   ```
3. **Instal dependensi:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Siapkan Environment Variables:**
   File `.env.example` telah dibuat sebelumnya, dan disalin menjadi `.env`. Sesuaikan nilainya jika perlu.

## Cara Penggunaan

Gunakan script `src/main.py` dari terminal.

### Scraping Satu Halaman Tunggal
Digunakan untuk mengekstrak data dari halaman detail (contoh: artikel blog, detail produk).
```bash
python src/main.py "http://example.com" --type single --export json
```

### Scraping Halaman List / Katalog
Digunakan untuk mengekstrak daftar item (contoh: daftar produk). Scraper sudah disesuaikan dengan contoh di `quotes.toscrape.com`.
```bash
python src/main.py "http://quotes.toscrape.com/" --type list --export csv
```

## Menjalankan Unit Test

Aplikasi ini dilengkapi dengan unit test berbasis `pytest`. Untuk menjalankannya:
```bash
pytest tests/
```

## Catatan Penting
- Script ini ditujukan untuk **tujuan pembelajaran**. 
- Mohon gunakan script ini secara bertanggung jawab, jangan membebani server target, dan hargai *Terms of Service* (ToS) serta `robots.txt` situs yang Anda kunjungi.
