import sqlite3
import prayer

def create_database(name):
    conn = sqlite3.connect("new_prayer.db")
    cur = conn.cursor()
    # cur.execute(f"CREATE TABLE IF NOT EXISTS (CityName TEXT, CountryName TEXT, CityLName TEXT, CountryLName TEXT, TimeZone FLOAT, Imsaak TEXT, Sunrise TEXT, SunriseDT TEXT, Noon TEXT, Sunset TEXT, Maghreb TEXT, Midnight TEXT, Today TEXT, TodayQamari TEXT)")
    cur.execute(f"CREATE TABLE IF NOT EXISTS {name}(TName TEXT, TData BLOB)")
    # cur.execute(f"CREATE TABLE IF NOT EXISTS test_prayer(TName TEXT, TData BLOB)")
    conn.commit()


def add_time(name, all_data):
    conn = sqlite3.connect("new_prayer.db")
    cur = conn.cursor()
    # cur.execute(f"INSERT INTO prayer_time(azan_sobh, azan_zohr) VALUES({az_sobh, az_zohr}); ")
    # cur.execute("INSERT INTO test_prayer VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?);", prayer_list)
    # cur.executemany(f"INSERT INTO {name} VALUES (?, ?);", prayer_list)
    # cur.execute(f"INSERT INTO {name}(TName, TData) VALUES ('ali', '152' );")
    cur.executemany(f"INSERT INTO {name} VALUES(?, ?);", all_data)
    conn.commit()

def drop_table(name):
    conn = sqlite3.connect("new_prayer.db")
    cur = conn.cursor()
    cur.execute(f"DROP TABLE {name}")
    conn.commit()
def read_data(name):
    conn = sqlite3.connect("new_prayer.db")
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM {name};")
    all_result = cur.fetchall()
    return all_result


data_name = 'test_prayer'
data_list = prayer.show_all_prayer()
data_list = tuple(data_list)
# data_list = ("mahdi", "152")
print(data_list)
# all_data = read_data("test_prayer")
# print(all_data)

# create_database(data_name)
add_time(data_name,data_list)