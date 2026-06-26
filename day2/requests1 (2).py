import requests 
from bs4 import BeautifulSoup

def getPer(code):
    url = f"https://finance.naver.com/item/main.nhn?code={code}"
    resp = requests.get(url)

    soup = BeautifulSoup(resp.text, "html.parser")
    result = soup.select_one("#_per")

    print(result.string)

getPer("005930")
getPer("402340")