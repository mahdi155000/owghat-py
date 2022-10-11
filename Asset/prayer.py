import requests
from datetime import datetime

api_month = 7
api_day = 0
options = {
    "city": "سبزوار",
    "month": api_month,
    "day": api_day

}
response= requests.get("https://api.keybit.ir/owghat", options)
# print(response.json())
prayer_time = response.json()
# print(azan_sobh)
#
# print()

prayer_time_list = []

def show_all_data(data_list:dict = prayer_time):
    data_name = []
    data_item = []
    for index, (key,value) in enumerate(data_list.items()):
        data_name.append(key)
        data_item.append(value)
    all_data = zip(data_name,data_item)
    all_data = list(all_data)
    all_data = all_data[:14]
    return all_data
def show_all_prayer(owghat:dict = prayer_time):
    time_list = []
    owghat = owghat[1][1:]
    return owghat


def prayer_database(owghat:dict = prayer_time):
    # time_name = []
    time_list = []
    # prayer_time = zip(time_name,time_list)
    # prayer_time = list(prayer_time)
    # prayer_time = prayer_time[5:13]
    # del prayer_time[2]
    # return  prayer_time
    time_list = time_list[5:14]
    del time_list[2]
    del time_list[-2]
    return time_list

def find_now_prayer(owghat:dict = show_all_prayer()):
    prayer_name = owghat
    now = datetime.now()
    # current_time = now.strftime("%H:%S")
    # azan_sobh = owghat["Imsaak"]
    # tolu_aftab = owghat["Sunrse"]
    # azan_zohr = owghat["Noon"]
    # ghorub_aftab = owghat["Sunset"]
    # azan_maghreb = owghat["Maghreb"]
    # nimeshab = owghat["Midnight"]

    # now = datetime(2022,9,25,4,34)
    print(now)
    imports_prayer = []
    for index, (pname, ptime) in enumerate(owghat):
        print(index, pname, ptime)
        if now.hour < int(ptime[0:2]):
            # print(pname)
            # print(ptime)
            # if now.minute < int(ptime[3:5]):
                # imports_prayer.append([pname, ptime])
            imports_prayer.append([pname, ptime])
        elif now.hour == int(ptime[0:2]):
            if now.minute < int(ptime[3:5]):
                imports_prayer.append([pname, ptime])
        elif now.hour > int(ptime[0:2]): # This line may not exists
            continue

    imports_prayer = imports_prayer[0]
    return imports_prayer


    # print(current_time)
    # print(now.hour, now.minute)
    # print(nimeshab[0:2])
    # print(nimeshab)
    # print(nimeshab[3:5])
print(prayer_database())