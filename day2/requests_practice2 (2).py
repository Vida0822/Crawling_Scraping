import requests 
from bs4 import BeautifulSoup

url = "https://finance.naver.com/"
resp = requests.get(url)

soup = BeautifulSoup(resp.text, "html.parser")
result = soup.select_one("#content > div.article > div.section > div.news_area._replaceNewsLink > div > ul > li:nth-child(1) > span > a")

print(result.string)