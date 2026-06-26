import requests 
from bs4 import BeautifulSoup

url = "https://finance.naver.com/item/main.nhn?code=005930"
resp = requests.get(url)

soup = BeautifulSoup(resp.text, "html.parser")
result = soup.select_one("#_per")

print(result.string)