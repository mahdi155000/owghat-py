import sqlite3
# import prayer
import os

DATABASE_PATH = os.path.dirname(__file__)

def create_database(name):
    conn = sqlite3.connect(DATABASE_PATH + "/new_prayer.db")
    cur = conn.cursor()
    # cur.execute(f"CREATE TABLE IF NOT EXISTS (CityName TEXT, CountryName TEXT, CityLName TEXT, CountryLName TEXT, TimeZone FLOAT, Imsaak TEXT, Sunrise TEXT, SunriseDT TEXT, Noon TEXT, Sunset TEXT, Maghreb TEXT, Midnight TEXT, Today TEXT, TodayQamari TEXT)")
    # cur.execute(f"CREATE TABLE IF NOT EXISTS {name}(DayMonth INT primary key ,  TData BLOB)")
    # cur.execute(f"CREATE TABLE IF NOT EXISTS test_prayer(TName TEXT, TData BLOB)")
    conn.execute(f"CREATE TABLE IF NOT EXISTS {name}(PDate TEXT primary key , Imsaak TEXT, Sunrise TEXT, Noon TEXT, Sunset TEXT, Maghreb TEXT, Midnight TEXT)")
    conn.commit()
    conn.close()


def add_time(name,day_month, all_data):
    conn = sqlite3.connect(DATABASE_PATH + "/new_prayer.db")
    cur = conn.cursor()
    # cur.execute(f"INSERT INTO prayer_time(azan_sobh, azan_zohr) VALUES({az_sobh, az_zohr}); ")
    # cur.execute("INSERT INTO test_prayer VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?);", prayer_list)
    # cur.executemany(f"INSERT INTO {name} VALUES (?, ?);", prayer_list)
    # cur.execute(f"INSERT INTO {name}(TName, TData) VALUES ('ali', '152' );")
    # cur.executemany(f"INSERT INTO {name} VALUES(?, ?);",day_month, all_data)
    # cur.execute("INSERT INTO prayer VALUES ('07/19', '04:19', '05:42', '11:26', '17:09', '17:27', '22:44')")
    # cur.execute(f"INSERT INTO {name} VALUES (?,?,?,?,?,?,?);",day_month, all_data[0], all_data[1], all_data[2], all_data[3], all_data[4], all_data[5])
    cur.execute(f"INSERT INTO {name} VALUES ('{day_month}', '{all_data[0]}', '{all_data[1]}', '{all_data[2]}', '{all_data[3]}', '{all_data[4]}', '{all_data[5]}');")
    conn.commit()
    conn.close()


def drop_table(name):
    conn = sqlite3.connect(DATABASE_PATH + "/new_prayer.db")
    cur = conn.cursor()
    cur.execute(f"DROP TABLE {name}")
    conn.commit()
    conn.close()


def read_data(name, pdate):
    conn = sqlite3.connect(DATABASE_PATH + "/new_prayer.db")
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM {name} WHERE PDate=?;",(pdate,))
    all_result = cur.fetchall()
    return all_result


data_name = 'new_prayer'
create_database("new_prayer")
# data_list = prayer.show_prayer_time()
# data_list = tuple(data_list)
# day = prayer.api_day
# month = prayer.api_month

# while True:
#     if month <= 12:
#         print(f"month is:{month}")
#         if day <= 30:
#             day +=1
#             print(f"day is: {day}")
#             add_time(data_name, str(month) + "/" + str(day), data_list)
#         else:
#             month +=1
#             day =1
#     else:
#         break


# day_month = str(month) + "/" + str(day)
# print(day_month)
# data_list = ("mahdi", "152")
# print(data_list)
# all_data = read_data("test_prayer")
# print(all_data)

# print(read_data(data_name, '1401-7-27'))
# create_database(data_name)
# add_time(data_name, day_month, data_list)
