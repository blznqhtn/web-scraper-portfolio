import urllib.robotparser
from urllib.parse import urlparse
import logging
from config.logger import setup_logger

logger = setup_logger("RobotParser")

class RobotTxtParser:
    """Service untuk memeriksa aturan robots.txt dari suatu website."""
    
    def __init__(self, user_agent: str = "*"):
        self.user_agent = user_agent
        self.parsers = {}  # Cache untuk robot parsers per domain
        
    def _get_base_url(self, url: str) -> str:
        parsed_url = urlparse(url)
        return f"{parsed_url.scheme}://{parsed_url.netloc}"
        
    def is_allowed(self, url: str) -> bool:
        """Memeriksa apakah URL diizinkan untuk di-scrape."""
        base_url = self._get_base_url(url)
        
        if base_url not in self.parsers:
            robots_url = f"{base_url}/robots.txt"
            rp = urllib.robotparser.RobotFileParser()
            rp.set_url(robots_url)
            try:
                rp.read()
                self.parsers[base_url] = rp
                logger.info(f"Berhasil membaca robots.txt dari {robots_url}")
            except Exception as e:
                logger.warning(f"Gagal membaca robots.txt dari {robots_url}: {e}. Asumsi diizinkan.")
                self.parsers[base_url] = None
                
        rp = self.parsers[base_url]
        if rp is None:
            return True
            
        is_allowed = rp.can_fetch(self.user_agent, url)
        if not is_allowed:
            logger.warning(f"Akses ke {url} dilarang oleh robots.txt")
            
        return is_allowed
