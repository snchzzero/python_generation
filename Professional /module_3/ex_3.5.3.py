from datetime import datetime, time

STORE_WORKTIME = {
    0: (time(hour=9, minute=0), time(hour=21, minute=0)),
    1: (time(hour=9, minute=0), time(hour=21, minute=0)),
    2: (time(hour=9, minute=0), time(hour=21, minute=0)),
    3: (time(hour=9, minute=0), time(hour=21, minute=0)),
    4: (time(hour=9, minute=0), time(hour=21, minute=0)),
    5: (time(hour=10, minute=0), time(hour=18, minute=0)),
    6: (time(hour=10, minute=0), time(hour=18, minute=0))
}


def late_again(date_time: str):
    current_t = datetime.strptime(date_time, '%d.%m.%Y %H:%M')
    weekday = current_t.weekday()
    if STORE_WORKTIME[weekday][0] > current_t.time() or current_t.time() >= STORE_WORKTIME[weekday][1]:
        print("Магазин не работает")
    else:
        st_ = datetime(
            year=current_t.year,
            month=current_t.month,
            day=current_t.day,
            hour=STORE_WORKTIME[weekday][1].hour,
            minute=STORE_WORKTIME[weekday][1].minute
        )
        print(int((st_-current_t).total_seconds()/60))



late_again(input())
late_again('07.11.2021 10:00')