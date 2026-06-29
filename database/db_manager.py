import os
from models.history_models import ScrapeHistory
from config.settings import settings

class DatabaseManager:
    """Manajer koneksi database aplikasi."""
    
    _instance = None
    
    @classmethod
    def get_history_db(cls) -> ScrapeHistory:
        """Mengambil instance ScrapeHistory, menjamin singleton-like behavior."""
        if cls._instance is None:
            # Parse path dari format sqlite:///...
            db_url = settings.DATABASE_URL
            if db_url.startswith("sqlite:///"):
                db_rel_path = db_url.replace("sqlite:///", "")
                base_dir = os.path.dirname(os.path.dirname(__file__))
                db_path = os.path.join(base_dir, db_rel_path)
                
                # Pastikan direktori database ada
                os.makedirs(os.path.dirname(db_path), exist_ok=True)
            else:
                # Default fallback jika bukan sqlite
                db_path = "history.db"
                
            cls._instance = ScrapeHistory(db_path)
            
        return cls._instance

db_manager = DatabaseManager()
