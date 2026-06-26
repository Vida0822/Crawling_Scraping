import requests 
from bs4 import BeautifulSoup

url = "https://finance.naver.com/"
resp = requests.get(url)

soup = BeautifulSoup(resp.text, "html.parser")
result = soup.select("#_topItems1 > tr > th > a")

for item in result:
    print(item.string)
