import logging
import os
import sys
from config.settings import settings

def setup_logger(name: str) -> logging.Logger:
    """Konfigurasi logger yang mencatat ke file dan terminal."""
    logger = logging.getLogger(name)
    
    # Menghindari penambahan handler berulang kali
    if not logger.hasHandlers():
        log_level = getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO)
        logger.setLevel(log_level)
        
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        # Log ke console
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
        
        # Log ke file
        log_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
        log_file = os.path.join(log_dir, "scraper.log")
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
        
    return logger
