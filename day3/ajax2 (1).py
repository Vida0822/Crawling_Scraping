import requests
url = "https://min-api.cryptocompare.com/data/v2/histoday?fsym=BTC&tsym=USD&limit=10"
resp = requests.get(url)
data = resp.json()
print(data.keys())
print(data['Err']['frontend']['message'])