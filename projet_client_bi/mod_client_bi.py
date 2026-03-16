import requests

url = 'http://localhost:5400/v1/bi/support'

reponse = requests.get(url)
data = reponse.json()  # dict

for element in data['data']['data']:
    print('=' * 50)
    for k, v in element.items():
        print(k, ':', v)
