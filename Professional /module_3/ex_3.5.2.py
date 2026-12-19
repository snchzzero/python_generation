from datetime import datetime, timedelta

def friday_13(date_start: str, date_end: str):
    date_start = datetime.strptime(date_start, '%d.%m.%Y')
    date_end = datetime.strptime(date_end, '%d.%m.%Y')

    current_date = date_start
    result = {}
    while current_date < date_end:
        weekday = current_date.weekday()
        if current_date.day == 13 and weekday not in result:
            result[weekday] = 1
        elif current_date.day == 13 and weekday in result:
            result[weekday] = result[weekday] + 1
        current_date += timedelta(days=1)
    print(*[result[i] for i in range(7)], sep='\n')

friday_13('01.01.0001', '31.12.9999')