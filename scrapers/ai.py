import requests
from bs4 import BeautifulSoup


def scrape_ai_news():

    url = "https://huggingface.co/blog"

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

    titles = soup.select("h3")

    for title in titles[:5]:

        articles.append({
            "title": title.text.strip(),
            "link": url,
            "source": "HuggingFace",
            "category": "AI"
        })

    return articles