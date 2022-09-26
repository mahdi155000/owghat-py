from Asset import prayer



if __name__ == "__main__":
    all_prayer = prayer.show_all_prayer()
    print(all_prayer)
    print("--------------------------------------------------")
    close_prayer = prayer.find_now_prayer()
    print(close_prayer)
