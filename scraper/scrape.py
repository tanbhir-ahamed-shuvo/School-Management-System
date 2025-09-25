# scraper/scrape.py
import argparse
import requests
import json
import os
import sys
from .parser import parse_books

# Add project root to Python path to allow imports from 'app'
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import SessionLocal
from app.models.scraped_resource import ScrapedResource

# Set a User-Agent header to mimic a browser and avoid being blocked
HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}

def create_cli_parser():
    """Creates and configures the command-line argument parser."""
    parser = argparse.ArgumentParser(description="Scrape book data from books.toscrape.com.")
    parser.add_argument('--pages', type=int, default=1, help='Number of pages to scrape.')
    parser.add_argument('--db', action='store_true', help='Flag to insert scraped data into the database.')
    return parser

def scrape_site(num_pages):
    """Iterates through pages, fetches HTML, and calls the parser."""
    all_books = []
    for page_num in range(1, num_pages + 1):
        # Use the main catalog page for demonstration
        url = f"http://books.toscrape.com/catalogue/page-{page_num}.html"
        try:
            response = requests.get(url, headers=HEADERS)
            response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
            books_on_page = parse_books(response.content, "http://books.toscrape.com/")
            all_books.extend(books_on_page)
            print(f"Scraped page {page_num}, found {len(books_on_page)} books.")
        except requests.RequestException as e:
            print(f"Error scraping page {page_num}: {e}")
            break
    return all_books

def save_to_json(data):
    """Saves the scraped data to a JSON file."""
    os.makedirs('scraper/samples', exist_ok=True)
    with open('scraper/samples/scraped.json', 'w') as f:
        json.dump(data, f, indent=4)
    print("Data saved to scraper/samples/scraped.json")

def save_to_db(data):
    """Connects to the database and performs a bulk insert."""
    db = SessionLocal()
    try:
        # Insert each record individually to handle duplicates
        inserted_count = 0
        for record in data:
            # Check if URL already exists
            existing = db.query(ScrapedResource).filter(ScrapedResource.url == record['url']).first()
            if not existing:
                db_record = ScrapedResource(**record)
                db.add(db_record)
                inserted_count += 1
        
        db.commit()
        print(f"Successfully inserted {inserted_count} new rows into the database.")
    except Exception as e:
        print(f"Error inserting data into database: {e}")
        db.rollback()
    finally:
        db.close()

def main():
    """Main function to orchestrate the scraping process."""
    parser = create_cli_parser()
    args = parser.parse_args()
    
    scraped_data = scrape_site(args.pages)
    
    if not scraped_data:
        print("No data was scraped. Exiting.")
        return

    save_to_json(scraped_data)

    if args.db:
        save_to_db(scraped_data)

if __name__ == "__main__":
    main()