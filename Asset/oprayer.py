from Asset import backend
import persiantools.jdatetime
from datetime import datetime, timedelta

def show_prayer():
    today = str(persiantools.jdatetime.JalaliDate.today())
    time_list = []
    time_name = []

    all_prayer = backend.read_data(backend.data_name, today)
    all_prayer = all_prayer[0]
    print(all_prayer)
    print("---------------------------------------------------------------------")

    prayer_dict = {0: "Date", 1: "Imsaak", 2: "Sunrise", 3: "Nooon", 4: "Sunset", 5: "Maghreb", 6: "Midnight"}

    now = datetime.now()
    imports_prayer = []
    for index, value in enumerate(all_prayer):
        if index == 0:
            print(value, f"{now.hour:02d}:{now.minute:02d}")
        else:
            print(index, prayer_dict[index], value)
            time_list.append(value)
            time_name.append(prayer_dict[index])

            prayer_hour = int(value[0:2])
            prayer_minute = int(value[3:5])
            if now.hour < prayer_hour or (now.hour == prayer_hour and now.minute < prayer_minute):
                imports_prayer.append([prayer_dict[index], value])

    prayer_time = list(zip(time_name, time_list))
    if imports_prayer:
        next_prayer = imports_prayer[0]
        # Calculate time left
        prayer_hour = int(next_prayer[1][0:2])
        prayer_minute = int(next_prayer[1][3:5])
        prayer_time_obj = now.replace(hour=prayer_hour, minute=prayer_minute, second=0, microsecond=0)
        if prayer_time_obj < now:
            prayer_time_obj += timedelta(days=1)
        time_left = prayer_time_obj - now
        hours, remainder = divmod(time_left.seconds, 3600)
        minutes = remainder // 60
        print(next_prayer)
        print(f"( you have left {hours:02d}:{minutes:02d})")
        return prayer_time, next_prayer, f"( you have left {hours:02d}:{minutes:02d})"
    else:
        print("No upcoming prayer for today.")
        return prayer_time, None, "( no prayer left today )"