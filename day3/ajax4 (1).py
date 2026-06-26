import requests
url = "https://api.chzzk.naver.com/service/v1/program-schedules/coming"
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
}
resp = requests.get(url, headers=headers)
data = resp.json()

for item in data['content']['programSchedules']:
    print(item['scheduleTitle'])