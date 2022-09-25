import sqlite3

def create_database():
    conn = sqlite3.connect("Asset/test_prayer.db")
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS prayer_time(azan_sobh INT, azan_zohr INT)")
    conn.commit()


def add_time(pryaer_list):
    conn = sqlite3.connect("Asset/test_prayer.db")
    cur = conn.cursor()
    # cur.execute(f"INSERT  INTO prayer_time(azan_sobh, azan_zohr) VALUES({az_sobh, az_zohr}); ")
    cur.execute("INSERT INTO prayer_time VALUES(?,?);", pryaer_list)
    conn.commit