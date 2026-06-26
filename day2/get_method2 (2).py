import requests 
from bs4 import BeautifulSoup

def getData(page):
    url = f"https://music.bugs.co.kr/newest/album/totalpicked?page={page}"
    resp = requests.get(url)

    soup = BeautifulSoup(resp.text, 'html.parser')
    result = soup.select("#container > section > div > ul > li > figure > figcaption > div.albumTitle > a")

    for item in result:
        print(item.string)

for i in range(1,10):
    getData(i)