# scraper/parser.py
from bs4 import BeautifulSoup

def parse_books(html_content, base_url="http://books.toscrape.com/"):
    """Parses the HTML content of a book listing page to extract book data."""
    soup = BeautifulSoup(html_content, 'html.parser')
    books = []
    
    # Find the current category from the breadcrumb navigation, default to "General" if not found
    category = "General"
    breadcrumb = soup.find('ul', class_='breadcrumb')
    if breadcrumb:
        breadcrumb_items = breadcrumb.find_all('li')
        if len(breadcrumb_items) > 1:
            category_element = breadcrumb_items[1].find('a')
            if category_element:
                category = category_element.get_text(strip=True)

    for item in soup.find_all('article', class_='product_pod'):
        title_element = item.h3.a
        title = title_element['title']
        
        # Construct the absolute URL for the book
        relative_url = title_element['href'].replace('../', '')
        url = f"{base_url}catalogue/{relative_url}"
        
        price_element = item.find('p', class_='price_color')
        price = price_element.get_text(strip=True) if price_element else "N/A"
        
        books.append({
            "title": title,
            "url": url,
            "category": category,
            "price": price
        })
    return books