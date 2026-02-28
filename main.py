import requests as rq
from datetime import datetime, timezone
import json
import discord as ds

utc = datetime.now(timezone.utc)

iso = utc.isoformat()

# print(iso)

params = {
    'delta': iso,
    'limit': '10',
    # 'page': '1',
    'sort': '-created-at',
    'tags': ['robotics'],
    'include': ['speakers', 'media']
}

res = rq.get('https://events.vtools.ieee.org/RST/events/api/public/v6/events/list.json', params=params)

js = res.json()

for i in js["data"]:
    try:
        print(i["attributes"]["title"])
        print(i['attributes']['speakers'])
        print(i['attributes']['media'])
        # print(i["attributes"][""])
    except:
        print("err")
        continue
