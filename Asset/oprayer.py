from Asset import backend
# import backend
import persiantools.jdatetime
from datetime import datetime
def show_prayer():
    today =str(persiantools.jdatetime.JalaliDate.today())
    # print(today)
    time_list = []
    time_name = []

    all_prayer = backend.read_data(backend.data_name, today)
    all_prayer = all_prayer[0]
    print(all_prayer)
    print("---------------------------------------------------------------------")

    prayer_dict = {0:"Date", 1:"Imsaak", 2:"Sunrise", 3:"Nooon", 4:"Sunset", 5:"Maghreb", 6:"Midnight"}

    now = datetime.now()
    # now = datetime(2022,9,25,4,34)
    imports_prayer = []
    for index, value in enumerate(all_prayer):
        if index == 0:
            print(value , str(now.hour)+":"+str(now.minute))
        else:
            print(index, prayer_dict[index], value)
            time_list.append(value)
            time_name.append(prayer_dict[index])

            if now.hour < int(value[0:2]):
                imports_prayer.append([prayer_dict[index], value])
            elif now.hour == int(value[0:2]):
                if now.minute < int(value[3:5]):
                    imports_prayer.append([prayer_dict[index], value])
            elif now.hour > int(value[0:2]):
                # print("This Pryaer is finished")
                # imports_prayer.append([prayer_dict[index], value])
                pass

        # print(index, prayer_dict[index], value)

    prayer_time = zip(time_name, time_list)
    prayer_time = list(prayer_time)
    imports_prayer = imports_prayer[0]
    return prayer_time , imports_prayer

# print(show_prayer()[1])