import requests 
from bs4 import BeautifulSoup

url = "https://finance.naver.com/"
resp = requests.get(url)

soup = BeautifulSoup(resp.text, "html.parser")
result = soup.select("#content > div.article > div.section > div.news_area._replaceNewsLink > div > ul > li > span > a")

for item in result:
    print(item.string)