from datetime import datetime, timedelta

def main (date: str, count: str):
    bord_date = datetime.strptime(date, '%d.%m.%Y')
    empty = 'Дни рождения не планируются'
    target_person = {}
    for i in range(0, int(count)):
        data = input().split()
        date_data = datetime.strptime(data[-1], '%d.%m.%Y')
        new_date_1 = date_data.replace(year=bord_date.year)
        new_date_2 = bord_date.replace(year=bord_date.year)
        if new_date_1 > new_date_2:
            diff = new_date_1 - new_date_2
        else:
            diff = new_date_2 - new_date_1
        if timedelta(days=0) < diff <= timedelta(days=7) or timedelta(days=353) < diff <= timedelta(days=360):
            if not target_person:
                target_person[date_data] = ' '.join(data[:-1])
                date_c = list(target_person.keys())[0]
            elif date_data > date_c:
                target_person.clear()
                target_person[date_data] = ' '.join(data[:-1])
                date_c = list(target_person.keys())[0]
    if not target_person:
        print(empty)
    else:
        print(list(target_person.values())[0])


#main(input(), input())
main('29.12.2021', '4')