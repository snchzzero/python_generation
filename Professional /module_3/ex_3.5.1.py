from datetime import date, time, datetime, timedelta

data = [('07:14', '08:46'),
        ('09:01', '09:37'),
        ('10:00', '11:43'),
        ('12:13', '13:49'),
        ('15:00', '15:19'),
        ('15:58', '17:24'),
        ('17:57', '19:21'),
        ('19:30', '19:59')]

def main(dates_: list):
    total = timedelta()
    for date_ in dates_:
        time_start = datetime.strptime(f'1900-01-01 {date_[0]}', '%Y-%m-%d %H:%M')
        time_end = datetime.strptime(f'1900-01-01 {date_[1]}', '%Y-%m-%d %H:%M')
        total += time_end - time_start
    print(total.seconds//60)

main(data)