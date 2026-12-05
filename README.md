# Book Scraper and Data Analysis

A beginner-friendly Python project that scrapes book information from
[Books to Scrape](https://books.toscrape.com/), saves the results to CSV,
and analyzes the collected data with Pandas.

## Features

- Scrapes all catalogue pages using Requests and Beautiful Soup.
- Extracts each book's title, price, star rating, and availability.
- Follows the website's Next link automatically.
- Exports the results to books.csv.
- Uses Pandas to calculate summary statistics and identify the most expensive books.
- Exports books priced below £30 to cheap_books.csv.
- Displays a histogram of book prices.

## Project files

book-scraper/
├── scraper.py
├── analysis.py
├── requirements.txt
├── README.md
└── .gitignore
The CSV files are generated when you run the scripts, so they are not included
in the Git repository by default.

## Requirements

- Python 3.9 or newer
- Internet connection

## Setup

Open a terminal in this project folder and create a virtual environment:

python -m venv .venv
Activate it on Windows:

.venv\Scripts\activate
Install the dependencies:

pip install -r requirements.txt
## Run the scraper

python scraper.py
This creates books.csv in the project folder.

## Analyze the data

After the scraper finishes, run:

python analysis.py
This prints summary information, creates cheap_books.csv, and displays
a price-distribution histogram.

## Data fields

| Column | Description |
|---|---|
| title | Book title |
| price | Price as a number in pounds |
| rating | Star rating from One to Five |
| availability | Availability text shown on the product listing |

## Notes

This project uses the educational Books to Scrape website. It is intended
for learning and demonstration. For other websites, check their terms,
robots.txt guidance, and applicable laws before scraping. Use reasonable
request timeouts and avoid sending excessive requests.

## Possible improvements

- Add automated tests.
- Add logging and retry handling for temporary network errors.
- Save a timestamp with each scrape.
- Compare prices across repeated runs.
- Add command-line options for the price threshold and output filename.