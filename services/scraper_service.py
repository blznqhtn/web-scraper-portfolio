import requests
from requests.exceptions import RequestException
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from typing import Dict, Any, List, Optional
import logging

from config.settings import settings
from config.logger import setup_logger
from services.robot_parser import RobotTxtParser
from services.parser_service import ParserService
from models.data_models import ScrapedData
from database.db_manager import db_manager
from utils.rate_limiter import RateLimiter

logger = setup_logger("ScraperService")

class ScraperService:
    """Service utama yang mengorkestrasi proses scraping."""
    
    def __init__(self, user_agent: str = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"):
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": user_agent})
        self.robot_parser = RobotTxtParser(user_agent)
        self.db = db_manager.get_history_db()
        
    @retry(
        stop=stop_after_attempt(settings.MAX_RETRIES),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type(RequestException),
        reraise=True
    )
    def _fetch_html(self, url: str) -> str:
        """Melakukan HTTP GET dengan mekanisme retry dan exponential backoff."""
        logger.info(f"Mengambil konten dari: {url}")
        response = self.session.get(url, timeout=10)
        
        # Raise exception jika status code 4xx atau 5xx
        response.raise_for_status()
        return response.text
        
    def scrape_single_page(self, url: str, selectors: Dict[str, str]) -> Optional[ScrapedData]:
        """Scrape data dari satu halaman tunggal."""
        if not self.robot_parser.is_allowed(url):
            logger.error(f"Scraping dihentikan: {url} dilarang oleh robots.txt")
            return None
            
        RateLimiter.wait()
        
        try:
            html_content = self._fetch_html(url)
            data = ParserService.parse(html_content, url, selectors)
            self.db.log_success(url, 1)
            logger.info(f"Berhasil scrape: {url}")
            return data
        except Exception as e:
            logger.error(f"Gagal scrape {url}: {e}")
            self.db.log_error(url, str(e))
            return None
            
    def scrape_list_page(self, url: str, container_selector: str, item_selectors: Dict[str, str]) -> List[ScrapedData]:
        """Scrape multi-item (list) dari sebuah halaman."""
        if not self.robot_parser.is_allowed(url):
            logger.error(f"Scraping dihentikan: {url} dilarang oleh robots.txt")
            return []
            
        RateLimiter.wait()
        
        try:
            html_content = self._fetch_html(url)
            results = ParserService.parse_multiple(html_content, url, container_selector, item_selectors)
            self.db.log_success(url, len(results))
            logger.info(f"Berhasil scrape {len(results)} item dari: {url}")
            return results
        except Exception as e:
            logger.error(f"Gagal scrape list dari {url}: {e}")
            self.db.log_error(url, str(e))
            return []
