import requests
from datetime import datetime



response = requests.get("https://api.keybit.ir/owghat")
parameters = {
#    "city": "سبزوار",
    "long":  57.678625,
    "lat": 36.210356
}
response= requests.get("https://api.keybit.ir/owghat", params=parameters)
# print(response.json())
prayer_time = response.json()
prayer_time = prayer_time["result"]
azan_sobh = prayer_time['azan_sobh']
azan_zohr = prayer_time['azan_zohr']
# print(azan_sobh)
#
# print()

prayer_time_list = []
def find_now_prayer(owghat:dict = prayer_time):
    prayer_name = owghat
    now = datetime.now()
    # current_time = now.strftime("%H:%S")
    # azan_sobh = owghat["azan_sobh"]
    # tolu_aftab = owghat["tolu_aftab"]
    # azan_zohr = owghat["azan_zohr"]
    # ghorub_aftab = owghat["ghorub_aftab"]
    # azan_maghreb = owghat["azan_maghreb"]
    # nimeshab = owghat["nimeshab"]

    time_list = []
    time_name = []
    for index, (key, value) in enumerate(prayer_name.items()):
        time_name.append(key)
        time_list.append(value)

    time_list = time_list[0:6]
    time_name = time_name[0:6]
    time_all = zip(time_list,time_name)
    # now = datetime(2022,9,18,13,15)
    # print(now)
    imports_prayer = []
    for index, (ptime, pname) in enumerate(time_all):
        if now.hour < int(ptime[0:2]):
            # print(ptime)
            imports_prayer.append([pname, ptime])
        elif now.hour > int(ptime[0:2]): # This line may not exists
            pass

    imports_prayer = imports_prayer[0]
    return imports_prayer


    # print(current_time)
    # print(now.hour, now.minute)
    # print(nimeshab[0:2])
    # print(nimeshab)
    # print(nimeshab[3:5])
def show_all_prayer(owghat:dict = prayer_time):
    return owghat