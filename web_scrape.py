import requests
from bs4 import BeautifulSoup

page_cnt=1

while True:
    url=f"https://quotes.toscrape.com/page/{page_cnt}/"
    res=requests.get(url)

    soup=BeautifulSoup(res.text,"lxml")
    quotes=soup.select("div.quote")
    if not quotes:
        print("no valid quotes")
        break

    with open(f"scraped_data/quote{page_cnt}.html","w",encoding="utf-8") as f:
        f.write(res.text)
        print(f"downloaded data from {page_cnt}")
    page_cnt+=1

all_quotes=[]
for i in range(1,11):
    with open(f"scraped_data/quote{i}.html","r",encoding="utf-8") as f:
        soup=BeautifulSoup(f.read(),"lxml")

    for s in soup.find_all("div",class_="quote"):
        quote=s.find("span",class_="text")
        author=s.find("small",class_="author")

        if quote and author:
            text=quote.get_text(strip=True)
            if "life" in text.lower():
                all_quotes.append({"quotes":text,"author":author.get_text(strip=True)})
all_quotes