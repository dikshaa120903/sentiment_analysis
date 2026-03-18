import os
import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

os.makedirs("data", exist_ok=True)

keywords = [

    # RELIANCE
    "Reliance Industries",
    "Reliance Power",
    "Reliance Infrastructure",
    "RIIL",
    "Network18",
    "Den Networks",
    "Mukesh Ambani",
    "Reliance stock",
    "Reliance share",

    # ADANI
    "Adani Enterprises",
    "Adani Power",
    "Adani Ports",
    "Adani Green",
    "Adani Wilmar",
    "Adani Total Gas",
    "Gautam Adani",
    "Adani stock",
    "Adani share"
]

headers = {
    "User-Agent": "Mozilla/5.0"
}

all_news = []


# ================= GOOGLE NEWS =================

for word in keywords:

    url = f"https://news.google.com/search?q={word.replace(' ','%20')}+stock&hl=en-IN&gl=IN&ceid=IN:en"

    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    articles = soup.find_all("a", class_="DY5T1d")

    for a in articles[:20]:

        title = a.text
        link = "https://news.google.com" + a["href"][1:]

        if title.strip() != "":
            all_news.append({
                "source": "google",
                "keyword": word,
                "title": title,
                "link": link,
                "time": datetime.now()
            })


# ================= MONEYCONTROL =================

for word in keywords:

    url = f"https://www.moneycontrol.com/news/tags/{word.replace(' ','-').lower()}.html"

    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    articles = soup.find_all("h2")

    for a in articles[:10]:

        title = a.text.strip()

        link_tag = a.find("a")

        if link_tag:
            link = link_tag.get("href")
        else:
            link = ""

        if title != "":
            all_news.append({
                "source": "moneycontrol",
                "keyword": word,
                "title": title,
                "link": link,
                "time": datetime.now()
            })


# ================= ECONOMIC TIMES =================

for word in keywords:

    url = f"https://economictimes.indiatimes.com/topic/{word.replace(' ','-')}"

    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    articles = soup.find_all("a")

    for a in articles[:40]:

        title = a.text.strip()
        link = a.get("href")

        if link and len(title) > 20:

            if link.startswith("/"):
                link = "https://economictimes.indiatimes.com" + link

            all_news.append({
                "source": "economictimes",
                "keyword": word,
                "title": title,
                "link": link,
                "time": datetime.now()
            })


df = pd.DataFrame(all_news)

print("Total news:", len(df))

df.to_csv("data/news.csv", index=False)

print("Saved data/news.csv")