from datetime import datetime, timedelta

def main(date_1: str, date_2: str):
    date_1 = datetime.strptime(date_1, '%d.%m.%Y')
    date_2 = datetime.strptime(date_2, '%d.%m.%Y')
    count = 1
    current_date = date_1
    while current_date <= date_2:
        if count == 1 and (current_date.day + current_date.month) % 2 != 0:
            count = 3

            if current_date.weekday() not in [0, 3]:
                print(current_date.strftime('%d.%m.%Y'))
                current_date = current_date + timedelta(days=count)
                continue
        if count == 3 and current_date.weekday() not in [0, 3]:
            print(current_date.strftime('%d.%m.%Y'))
        current_date = current_date + timedelta(days=count)

main(input(), input())

#main('01.11.2021', '10.11.2021')
#print()
main('07.03.2021', '13.03.2021')
print()

main('06.11.2021', '27.11.2021')
