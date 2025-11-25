import json
import time

import requests

with open("data.txt", encoding="utf8") as rf:
    shops = rf.read().splitlines()


result = []

for shop in shops:
    resp = requests.get(
        "https://restapi.amap.com/v3/geocode/geo?parameters",
        params={
            "key": "0f6c0df029827ff2223f513547f390ce",
            "address": shop,
            "city": "nanjing",
            "output": "json",
        }
    )
    data = resp.json()
    print(data)
    if data["status"] == "0":
        continue
    time.sleep(1)
    lng, lat = data["geocodes"][0]["location"].split(",")
    result.append({
        "name": shop,
        "lng": float(lng),
        "lat": float(lat)
    })


with open("data.json", "w") as wf:
    json.dump(result, wf)