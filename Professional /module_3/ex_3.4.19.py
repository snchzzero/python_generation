from datetime import datetime, timedelta

def schedule(date_start: str):
    date_start = datetime.strptime(date_start, '%d.%m.%Y')
    next_date = date_start
    for i in range(1, 11):
        if i == 1:
            print(next_date.date().strftime('%d.%m.%Y'))
            continue
        next_date = next_date + timedelta(days=i)
        print(next_date.date().strftime('%d.%m.%Y'))


schedule(input())
schedule('05.11.2021')

#schedule(input())