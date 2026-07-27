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

    links = soup.find_all("a", href=True)

    for link in links:

        href = link["href"]
        title = link.text.strip()

        # حذف اطلاعات اضافی مثل نویسنده و تعداد کامنت
        if "    " in title:
            title = title.split("    ")[0].strip()

        if "/blog/" in href and title and title.lower() != "view all":

            if href.startswith("/"):
                href = "https://huggingface.co" + href

            articles.append({
                "title": title,
                "link": href,
                "source": "HuggingFace",
                "category": "AI"
            })

    return articles[:5]