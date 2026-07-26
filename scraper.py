import requests
from bs4 import BeautifulSoup


def scrape_hacker_news():

    url = "https://news.ycombinator.com/"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "lxml")

    articles = []

    titles = soup.select(".titleline a")

for title in titles[:10]:

    link = title.get("href")

    if link.startswith("http"):
        articles.append({
            "title": title.text,
            "link": link
        })
        articles.append({
            "title": title.text,
            "link": title["href"]
        })

    return articles