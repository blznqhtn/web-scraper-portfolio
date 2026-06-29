import argparse
import sys
import os

# Menambahkan direktori root ke sys.path agar bisa import module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.scraper_service import ScraperService
from utils.exporter import Exporter
from config.logger import setup_logger

logger = setup_logger("Main")

def main():
    parser = argparse.ArgumentParser(description="Web Scraper CLI")
    parser.add_argument("url", help="URL target untuk di-scrape")
    parser.add_argument("--type", choices=["single", "list"], default="single", 
                        help="Tipe scraping: 'single' untuk satu halaman, 'list' untuk banyak item di satu halaman")
    parser.add_argument("--export", choices=["csv", "json"], help="Format export data")
    
    args = parser.parse_args()
    
    scraper = ScraperService()
    
    results = []
    
    if args.type == "single":
        # Contoh konfigurasi selector untuk single page (misal: artikel/produk detail)
        # Pada skenario nyata, konfigurasi ini sebaiknya dipisah ke file JSON/YAML
        selectors = {
            "h1": "h1",
            "p_text": "p"
        }
        logger.info(f"Memulai single page scraping untuk: {args.url}")
        data = scraper.scrape_single_page(args.url, selectors)
        if data:
            results.append(data)
            print(f"Hasil: {data.to_dict()}")
            
    elif args.type == "list":
        # Contoh konfigurasi selector untuk list page (misal: http://quotes.toscrape.com/)
        container_selector = ".quote"
        item_selectors = {
            "text": ".text",
            "author": ".author",
            "tags": ".tags"
        }
        logger.info(f"Memulai list page scraping untuk: {args.url}")
        scraped_list = scraper.scrape_list_page(args.url, container_selector, item_selectors)
        if scraped_list:
            results.extend(scraped_list)
            print(f"Berhasil mengambil {len(results)} item.")
            for item in results[:2]: # Tampilkan 2 pertama sebagai contoh
                print(f"Sample: {item.to_dict()}")
                
    if args.export and results:
        filename = f"export_{args.type}.{args.export}"
        if args.export == "csv":
            Exporter.to_csv(results, filename)
        elif args.export == "json":
            Exporter.to_json(results, filename)
        logger.info(f"Data diekspor ke {filename}")

if __name__ == "__main__":
    main()
