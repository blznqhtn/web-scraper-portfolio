# Arsitektur Proyek Web Scraper

Proyek ini menggunakan pola desain arsitektur yang terstruktur agar kode mudah dibaca, dikembangkan, dan diuji (Clean Architecture & Service Oriented).

## 1. Lapisan Model (`models/`)
Merupakan representasi data murni (*Domain Layer*).
- `data_models.py`: Menggunakan `dataclass` untuk merepresentasikan satu baris data hasil ekstraksi (`ScrapedData`).
- `history_models.py`: Mengatur schema untuk mencatat log aktivitas scraping ke dalam SQLite (table `scrape_history`).

## 2. Lapisan Utilitas (`utils/`)
Berisi alat bantu yang independen terhadap logika bisnis utama:
- `exporter.py`: Mengubah `List[ScrapedData]` menjadi file CSV atau JSON.
- `rate_limiter.py`: Mengatur *delay* secara acak (memanfaatkan `time.sleep`) agar bot terlihat lebih organik dan menghindari ban.

## 3. Lapisan Layanan / Service (`services/`)
Merupakan inti (*Core Layer*) dari logika aplikasi:
- `robot_parser.py`: Mengelola pemrosesan `robots.txt` suatu website. Hasil parsing di-cache dalam memory agar tidak berulang kali meminta file `robots.txt` pada domain yang sama.
- `parser_service.py`: Bertanggung jawab atas ekstraksi elemen spesifik (seperti H1, tag P) menggunakan perpustakaan `beautifulsoup4`. Service ini tidak melakukan HTTP request, ia murni mengambil input berupa string HTML mentah, menjadikannya mudah diuji (*testable*).
- `scraper_service.py`: Mengorkestrasi HTTP Request menggunakan `requests` dan `tenacity`. Service ini menangani *exponential backoff*, validasi `robots.txt`, *rate limiting*, mengambil konten, memanggil `ParserService`, dan terakhir mencatat hasilnya melalui `DatabaseManager`.

## 4. Lapisan Infrastruktur / Database (`database/`)
- `db_manager.py`: Mengimplementasikan singleton-pattern untuk mengakses database SQLite, sehingga koneksi terpusat.

## 5. Lapisan Konfigurasi (`config/`)
- `settings.py`: Mengambil *environment variables* menggunakan `python-dotenv`.
- `logger.py`: Mengkonfigurasi Python `logging` agar menampilkan pesan di konsol sekaligus mencatat ke file teks di folder `logs/`.

## Alur Kerja (Workflow)
1. User menjalankan perintah dari CLI (`src/main.py`).
2. CLI membaca argument dan memanggil `ScraperService`.
3. `ScraperService` mengecek izin dari `RobotTxtParser`. Jika ditolak, proses berhenti.
4. `RateLimiter` menahan proses (delay) selama sekian detik.
5. `ScraperService` melakukan HTTP GET request (dengan toleransi *retry*).
6. Hasil HTML diteruskan ke `ParserService`.
7. `ParserService` mengembalikan `ScrapedData`.
8. `ScraperService` melaporkan keberhasilan (atau kegagalan) ke `db_manager` (tersimpan di `history.db`).
9. Hasil data dikumpulkan dan, jika diminta, diekspor menggunakan `Exporter` ke `.csv` atau `.json`.
