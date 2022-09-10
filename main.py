import requests
from Asset import backend


response = requests.get("https://api.keybit.ir/owghat")


print(response.status_code)
print(response.json())
parameters = {
#    "city": "سبزوار",
    "long":  57.678625,
    "lat": 36.210356
}
response= requests.get("https://api.keybit.ir/owghat", params=parameters)
print(response.json())

prayer_time = response.json()

azan_sobh = prayer_time["result"]['azan_sobh']
azan_zohr = prayer_time["result"]['azan_zohr']
print(azan_sobh)

prayer_list = (azan_sobh, azan_zohr)
backend.add_time(pryaer_list=prayer_list)