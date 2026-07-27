from scrapers.hacker_news import scrape_hacker_news
from scrapers.ai import scrape_ai_news

from database import create_database, save_news
from datetime import datetime


def run_scraper(scraper, category):

    news = scraper()

    for item in news:

        save_news(
            title=item["title"],
            category=category,
            source=item["source"],
            link=item["link"],
            date=datetime.now().strftime("%Y-%m-%d %H:%M")
        )

        print("Saved:", item["title"])


def main():

    create_database()

    scrapers = [
            (scrape_ai_news, "AI"),
            (scrape_hacker_news, "Technology")
    ]

    for scraper, category in scrapers:
        run_scraper(scraper, category)


if __name__ == "__main__":
    main()