import sqlite3
from typing import Optional
import datetime

class ScrapeHistory:
    """Kelas untuk mengelola riwayat scraping ke database SQLite."""
    
    def __init__(self, db_path: str):
        self.db_path = db_path
        self._init_db()
        
    def _init_db(self):
        """Membuat tabel history jika belum ada."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS scrape_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    url TEXT NOT NULL,
                    status TEXT NOT NULL,
                    items_count INTEGER DEFAULT 0,
                    error_message TEXT,
                    scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.commit()
            
    def log_success(self, url: str, items_count: int):
        """Mencatat scraping yang sukses."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO scrape_history (url, status, items_count) VALUES (?, ?, ?)',
                (url, 'SUCCESS', items_count)
            )
            conn.commit()
            
    def log_error(self, url: str, error_message: str):
        """Mencatat scraping yang gagal."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO scrape_history (url, status, error_message) VALUES (?, ?, ?)',
                (url, 'FAILED', error_message)
            )
            conn.commit()
