from scrapers.hacker_news import scrape_hacker_news


news = scrape_hacker_news()


for item in news:
    print(item["title"])
    print(item["link"])
    print("----------------")