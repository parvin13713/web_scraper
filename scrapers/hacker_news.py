import requests
from bs4 import BeautifulSoup


def scrape_hacker_news():

    url = "https://news.ycombinator.com/"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=10
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "lxml")

    articles = []

    titles = soup.select(".titleline a")

    for title in titles[:10]:

        link = title.get("href")

        if link and link.startswith("http"):

            articles.append({
                "title": title.text,
                "link": link,
                "source": "Hacker News"
            })

    return articles