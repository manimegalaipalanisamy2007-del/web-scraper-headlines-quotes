import requests
import json
import time
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com/"

def scrape_quotes():
    all_quotes = []
    url = BASE_URL

    while url:
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            quotes = soup.select(".quote")

            for quote in quotes:
                text = quote.select_one(".text").get_text(strip=True)
                author = quote.select_one(".author").get_text(strip=True)

                tags = [
                    tag.get_text(strip=True)
                    for tag in quote.select(".tag")
                ]

                all_quotes.append({
                    "quote": text,
                    "author": author,
                    "tags": tags
                })

            next_page = soup.select_one("li.next a")

            if next_page:
                url = BASE_URL + next_page["href"]
                time.sleep(1)
            else:
                url = None

        except requests.RequestException as error:
            print("Error:", error)
            break

    return all_quotes


if __name__ == "__main__":
    data = scrape_quotes()

    with open("quotes.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    with open("quotes.txt", "w", encoding="utf-8") as f:
        for item in data:
            f.write(item["quote"] + "\n")
            f.write("Author: " + item["author"] + "\n\n")

    print("Total quotes collected:", len(data))
    print("Quotes saved successfully!")