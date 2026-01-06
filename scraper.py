import requests
from bs4 import BeautifulSoup

URL = "https://example.com"

def fetch_page(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text

def parse_content(html):
    soup = BeautifulSoup(html, "html.parser")
    title = soup.title.text if soup.title else "No title found"
    links = [a.get("href") for a in soup.find_all("a", href=True)]
    return title, links

def main():
    print("Advanced Web Scraper")
    html = fetch_page(URL)
    title, links = parse_content(html)

    print("Page Title:", title)
    print("\nLinks Found:")
    for link in links:
        print("-", link)

if __name__ == "__main__":
    main()
