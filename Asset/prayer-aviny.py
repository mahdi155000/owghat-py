import requests
from datetime import datetime


city_code = "822" 
response= requests.get("https://prayer.aviny.com/api/prayertimes/"+ city_code)
# print(response.json())
prayer_time = response.json()
azan_sobh = prayer_time['Imsaak']
azan_zohr = prayer_time['Noon']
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
    # time_name = []
    # for index, (key, value) in enumerate(owghat.items()):
    for i, b in enumerate(owghat.items()):
        # print(list(b))
        time_list.append(list(b))
        # time_name.append(key)
        # time_list.append(value)
        # print(index, key, value)
    # prayer_time = zip(time_name,time_list)
    # prayer_time = list(prayer_time)
    # prayer_time = prayer_time[5:12]
    # del prayer_time[2]
    # return  prayer_time
    time_list = time_list[5:12]
    del time_list[2]
    return time_list

def prayer_database(owghat:dict = prayer_time):
    # time_name = []
    time_list = []
    for index, (key, value) in enumerate(owghat.items()):
    # for i, b in enumerate(owghat.items()):
        # print(list(b))
        # time_list.append(list(b))
        # time_name.append(key)
        time_list.append(value)
        # print(index, key, value)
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
