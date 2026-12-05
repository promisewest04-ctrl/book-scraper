"""Build a Python scraper that extracts book information from the website and saves it into a CSV file"""
from itertools import groupby

# Connect to the website using Requests
import requests
from bs4 import BeautifulSoup
import csv
from urllib.parse import urljoin



START_URL = "https://books.toscrape.com/"
OUTPUT_FILE = "books.csv"
FIELDNAMES = ['title', 'price', 'rating', 'availability']


def get_soup(url, session):
    """Download a page and return its parsed HTML"""
    response = session.get(url, timeout=15)
    response.raise_for_status()
    return BeautifulSoup(response.text, 'html.parser')



def scrape_books(books_to_scrape):
    """Extract book details from the product elements on one page"""
    page_books = []
    for book in books_to_scrape:
        title_element = book.find('h3').find('a')
        book_title = title_element.get('title', '').strip()

        # Extracts book prices
        price_element = book.find('p', class_='price_color')
        price_text = price_element.get_text(strip=True)
        price_text = price_text.replace('Â£', '').replace('£', '')
        book_price = float(price_text)

        # Extracts book ratings
        rating_element = book.find('p', class_='star-rating')
        rating_class = rating_element.get('class', [])
        book_rating = rating_class[1] if len(rating_class) > 1 else "unknown"

        # Extract availability
        availability_element = book.find('p', class_='instock availability')
        availability = availability_element.get_text(strip=True)

        # print(f"{book_title} - {book_price} - {book_rating} - {availability}")

        # Scrape multiple pages using pagination
        page_books.append(
            {
                'title': book_title,
                "price": book_price,
                "rating": book_rating,
                "availability": availability
            }
        )
    return page_books



def scrape_all_pages(start_url=START_URL):
    """Scrape every catalogue page and return all collected books"""
    current_url = start_url
    all_books = []
    page_number = 1

    #Reuse one HTTP session for all page requests
    with requests.Session() as session:
        while current_url:
            print(f"Scraping page {page_number}....")

            soup = get_soup(current_url, session)
            books_on_page = soup.find_all("article", class_='product_pod')

            page_books = scrape_books(books_on_page)
            all_books.extend(page_books)

            next_button = soup.find('li', class_='next')
            if next_button is None:
                break

            next_link = next_button.find('a')
            if next_link is None or not next_link.get('href'):
                break

            next_page_url = urljoin(current_url, next_link['href'])
            if next_page_url == current_url:
                print("Samee page detected. Stopping scraper.")
                break

            print("Current URL:", current_url)
            print("Next URL:", next_page_url)

            current_url = next_page_url
            page_number += 1

        print(f"Scraping complete. Total books scraped: {len(all_books)}")
        return all_books


# Save the results into CSV
def export_to_csv(book_data, filename=OUTPUT_FILE):
    """Write the collected book dictionaries to a CSV file"""
    if not book_data:
        print("No book data was collected. CSV file was not created.")
        return

    with open(filename, 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(book_data)

    print(f"Saved {len(book_data)} books to {filename}")


def main():
    """Run the scraper and export the collected data"""
    books = scrape_all_pages()

    print("Books collected:", len(books))

    export_to_csv(books)



if __name__ == '__main__':
    main()
