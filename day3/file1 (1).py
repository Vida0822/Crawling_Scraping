import requests

for i in range(1,5):
    url = f"https://store.kyobobook.co.kr/api/gw/best/best-seller/online?page={i}&per=20&period=001&dsplDvsnCode=000&dsplTrgtDvsnCode=001"
    headers = {
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36",
        "accept-language": "ko-KR,ko;q=0.9",
        "x-api-gw-key": "eyJhbGciOiJkaXIiLCJlbmMiOiJBMjU2R0NNIn0..SCT04EdOSZgf8A6M.9ZEoV7URVgFrDKo2jNveEAezrcbimJmT3UNtcBzw4r1JJ-Kn-nigQ79O-FjHmOHCx_w2Rwpya99dW7H-zFiNLvLzfL-Z8a21SgBaCtj9m8pAWn_y9zbdILn6_P2HnQMaBy7EpVi0.R7yaC9kX1fo9O3257RCpHw"
    }
    resp = requests.get(url, headers=headers)
    data = resp.json()

    for item in data['data']['bestSeller']:
        print(item['cmdtName'])