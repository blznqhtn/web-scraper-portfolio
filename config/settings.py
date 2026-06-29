import os
from dotenv import load_dotenv

# Memuat environment variables dari file .env
load_dotenv()

class Settings:
    """Kelas untuk mengelola konfigurasi aplikasi."""
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    MAX_RETRIES: int = int(os.getenv("MAX_RETRIES", 3))
    DELAY_SECONDS: float = float(os.getenv("DELAY_SECONDS", 2.0))
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///database/history.db")
    
    # Path untuk menyimpan hasil export
    EXPORT_DIR: str = os.path.join(os.path.dirname(os.path.dirname(__file__)), "exports")
    
    @classmethod
    def ensure_directories(cls):
        """Memastikan direktori yang dibutuhkan ada."""
        os.makedirs(cls.EXPORT_DIR, exist_ok=True)
        os.makedirs(os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs"), exist_ok=True)

# Inisialisasi pengaturan (singleton-like behavior)
settings = Settings()
