from datetime import datetime, timedelta, time

def schedule(date_start: str, date_end: str):
    date_start = datetime.strptime(f'1999-12-31 {date_start}', '%Y-%m-%d %H:%M')
    date_end = datetime.strptime(f'1999-12-31 {date_end}', '%Y-%m-%d %H:%M')

    time_lesson = 45
    time_break = 10

    current_time = date_start
    while current_time < date_end:
        if current_time + timedelta(minutes=time_lesson) <= date_end:
            print(
                f"{current_time.time().strftime('%H:%M')} - "
                f"{(current_time + timedelta(minutes=time_lesson)).time().strftime('%H:%M')}"
            )
        current_time = current_time + timedelta(minutes=time_break + time_lesson)


schedule(input(), input())
schedule('11:00', '11:45')
