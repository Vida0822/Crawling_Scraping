import requests
url = "https://comic.naver.com/api/home/component?type=DAILY_WEBTOON&order="
resp = requests.get(url)
data = resp.json()

for item in data['titleList']:
    print(item['titleName'])