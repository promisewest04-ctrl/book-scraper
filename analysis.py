"""
Analyze the data collected by scraper.py.

Run this file after books.csv has been created:
    python analysis.py
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


INPUT_FILE = "books.csv"


def load_data(filename=INPUT_FILE):
    """Load the scraped CSV file into a pandas DataFrame."""
    csv_path = Path(filename)

    if not csv_path.exists():
        raise FileNotFoundError(
            f"{filename} was not found. Run 'python scrap.py' first."
        )

    df = pd.read_csv(csv_path)

    if df.empty:
        raise ValueError(f"{filename} exists, but it contains no book records.")

    required_columns = {"title", "price", "rating", "availability"}
    missing_columns = required_columns.difference(df.columns)

    if missing_columns:
        raise ValueError(
            f"The CSV is missing these columns: {', '.join(sorted(missing_columns))}"
        )

    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df = df.dropna(subset=["price"])

    return df


def show_summary(df):
    """Print basic information and useful summaries."""
    print("\n--- DATASET OVERVIEW ---")
    print(f"Rows and columns: {df.shape}")
    print(f"Average book price: £{df['price'].mean():.2f}")

    most_expensive = df.loc[df["price"].idxmax()]
    print("\nMost expensive book:")
    print(f"{most_expensive['title']} — £{most_expensive['price']:.2f}")

    print("\n--- 10 MOST EXPENSIVE BOOKS ---")
    top_10 = df.nlargest(10, "price")
    print(top_10[["title", "price"]].to_string(index=False))

    print("\n--- BOOK COUNT BY RATING ---")
    print(df["rating"].value_counts().reindex(
        ["One", "Two", "Three", "Four", "Five"], fill_value=0
    ))


def export_cheap_books(df, maximum_price=30, filename="cheap_books.csv"):
    """Save books costing less than the chosen price."""
    cheap_books = df[df["price"] < maximum_price]
    cheap_books.to_csv(filename, index=False)
    print(
        f"\nSaved {len(cheap_books)} books priced below £{maximum_price:.2f} "
        f"to {filename}"
    )


def plot_price_distribution(df):
    """Display a histogram of book prices."""
    plt.hist(df["price"], bins=10)
    plt.title("Distribution of Book Prices")
    plt.xlabel("Book Price (£)")
    plt.ylabel("Number of Books")
    plt.tight_layout()
    plt.show()


def main():
    df = load_data()
    show_summary(df)
    export_cheap_books(df)
    plot_price_distribution(df)


if name == "main":
    main()