import requests 
from bs4 import BeautifulSoup

def getData(page):
    url = f"https://finance.naver.com/item/board.naver?code=005380&page={page}"
    headers = {
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
    }
    resp = requests.get(url, headers=headers)

    soup = BeautifulSoup(resp.text, 'html.parser')
    result = soup.select("#content > div.section.inner_sub > table.type2 > tbody > tr > td.title > a")

    for item in result:
        print(item.text)

getData(1)
getData(2)
getData(3)