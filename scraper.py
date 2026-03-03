import sys
import requests
from bs4 import BeautifulSoup

def page_info(url):
    res = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    return BeautifulSoup(res.text, "html.parser")

def page_title(soup):
    if soup.title:
        return soup.title.string.strip()
    return "No title"

def page_body(soup):
    body = []
    for s in soup.find_all("script"):
        s.decompose()

    for s in soup.find_all("style"):
        s.decompose()

    paragraphs = soup.find_all("p")

    for p in paragraphs:
        text = p.get_text().strip()
        if text != "":
            body.append(text)
    return body

def page_link(soup):
    links = []
    for a in soup.find_all("a"):
        href = a.get("href")
        if href and (href.startswith("http") or href.startswith("/")):
            links.append(href)
    return links

if len(sys.argv) < 2:
    print("Enter URL")
    sys.exit()

url = sys.argv[1]

soup = page_info(url)
print()
print("page Title:-" , page_title(soup))
print()

print("page Body:-\n")
for line in page_body(soup):
    print(line)
    print()
    
print("page  Link :-\n")
for link in page_link(soup):
    print(link)