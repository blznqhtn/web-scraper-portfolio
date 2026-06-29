import csv
import json
import os
from typing import List
from models.data_models import ScrapedData
from config.settings import settings

class Exporter:
    """Kelas utilitas untuk mengekspor data hasil scraping."""
    
    @staticmethod
    def to_csv(data: List[ScrapedData], filename: str):
        """Mengekspor daftar ScrapedData ke file CSV."""
        if not data:
            return
            
        filepath = os.path.join(settings.EXPORT_DIR, filename)
        settings.ensure_directories()
        
        # Ambil fieldnames dari item pertama
        first_item_dict = data[0].to_dict()
        fieldnames = list(first_item_dict.keys())
        
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for item in data:
                writer.writerow(item.to_dict())
                
    @staticmethod
    def to_json(data: List[ScrapedData], filename: str):
        """Mengekspor daftar ScrapedData ke file JSON."""
        filepath = os.path.join(settings.EXPORT_DIR, filename)
        settings.ensure_directories()
        
        dict_data = [item.to_dict() for item in data]
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(dict_data, f, ensure_ascii=False, indent=4)
