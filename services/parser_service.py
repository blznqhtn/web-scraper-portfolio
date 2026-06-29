from bs4 import BeautifulSoup
from typing import Dict, Any, List
from models.data_models import ScrapedData
import logging
from config.logger import setup_logger

logger = setup_logger("ParserService")

class ParserService:
    """Service untuk mem-parsing HTML menjadi data terstruktur."""
    
    @staticmethod
    def parse(html_content: str, url: str, selectors: Dict[str, str]) -> ScrapedData:
        """
        Memparsing HTML menggunakan BeautifulSoup berdasarkan konfigurasi selector.
        
        :param html_content: Konten HTML mentah.
        :param url: URL asal dari halaman web.
        :param selectors: Dictionary berisi nama field dan CSS selector-nya.
                          Contoh: {"title": "h1.title", "price": ".price_color"}
        :return: Objek ScrapedData.
        """
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Ekstrak title halaman web secara default
        page_title = soup.title.string if soup.title else None
        
        extracted_data = {}
        for field_name, selector in selectors.items():
            element = soup.select_one(selector)
            if element:
                extracted_data[field_name] = element.get_text(strip=True)
            else:
                extracted_data[field_name] = None
                logger.debug(f"Elemen dengan selector '{selector}' tidak ditemukan untuk field '{field_name}'.")
                
        return ScrapedData(url=url, title=page_title, data=extracted_data)
        
    @staticmethod
    def parse_multiple(html_content: str, url: str, container_selector: str, item_selectors: Dict[str, str]) -> List[ScrapedData]:
        """
        Memparsing list item (misal: list produk atau artikel).
        """
        soup = BeautifulSoup(html_content, 'html.parser')
        containers = soup.select(container_selector)
        
        results = []
        for container in containers:
            extracted_data = {}
            for field_name, selector in item_selectors.items():
                element = container.select_one(selector)
                extracted_data[field_name] = element.get_text(strip=True) if element else None
                
            results.append(ScrapedData(url=url, data=extracted_data))
            
        return results
