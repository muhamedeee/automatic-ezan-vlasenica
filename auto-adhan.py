import requests
import datetime
import time
import pygame

vlasenica_id = 100
ezan = "ezan.mp3"

def get_prayertime():
    url = f"https://api.vaktija.ba/vaktija/v1/100"
    response = requests.get(url).json()
    return response["vakat"]

def play_ezan():
    pygame.mixer.init()
    pygame.mixer.music.load()
    pygame.mixer.music.play()
    pygame.mixer.music.set_volume(2.0)
    while pygame.mixer.music.get_busy():
        time.sleep(1)

def main():
    prayer_time = get_prayertime()
    dates = datetime.date.today()

    prayer_datetimes = []
    for i in prayer_time:
        hour, minute = map(int, i.split(":"))
        prayer_datetimes.append(datetime.datetime(dates.year, dates.month, dates.day, hour, minute))

    print("Today's prayer times:")
    for pt in prayer_datetimes:
        print(pt.strftime("%H:%M"))

    while True:
        now = datetime.datetime.now()
        for i in prayer_datetimes:
            if now.strftime("%H:%M") == i.strftime("%H:%M"):
                play_ezan()
                time.sleep(60)
        time.sleep(5)

if __name__ == "__main__":
    main()

