import requests 
from bs4 import BeautifulSoup

url = "https://finance.naver.com/item/board.naver?code=005380"
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
}
resp = requests.get(url, headers=headers)
print(resp.text)
print("현대차" in resp.text)