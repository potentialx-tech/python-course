# A bookstore catalog with responsible web scraping
import time
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup

SITE = "http://localhost:8000/"
AGENT = "CourseReader/1.0"
robots = RobotFileParser(SITE + "robots.txt")
robots.read()


def show_books(page):
    for book in page.find_all("article", class_="book"):
        title = book.find("h2").get_text(strip=True)
        tag = book.find("p", class_="author")
        if tag is None:
            author = "unknown author"
        else:
            author = tag.get_text(strip=True)
        print(f"{title} · {author}")


for name in ["index.html", "page2.html", "private/customers.html"]:
    url = SITE + name
    if not robots.can_fetch(AGENT, url):
        print("robots.txt doesn't allow:", name)
        continue

    headers = {"User-Agent": AGENT}
    response = requests.get(url, headers=headers, timeout=5)
    page = BeautifulSoup(response.content, "html.parser")
    show_books(page)
    time.sleep(1)
