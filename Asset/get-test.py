#!/bin/python3
import requests

city_code = "822"
aparam = {
    "day": "10"
}
#response= requests.get("https://prayer.aviny.com/api/prayertimes/"+ city_code)
response= requests.get("https://api.keybit.ir/ayamidanid")
print(response.json())
#prayer_time = response.json()

#print(prayer_time)
