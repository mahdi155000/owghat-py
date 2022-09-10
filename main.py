import requests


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
print(azan_sobh)