from datetime import datetime

def count_between(dates_line: str):
    result = []
    dates_list = dates_line.split()
    for (index, date) in enumerate(dates_list):
        if index + 1 != len(dates_list):
            days = (
                    datetime.strptime(dates_list[index + 1], '%d.%m.%Y') -
                    datetime.strptime(date, '%d.%m.%Y')
            )
            result.append(abs(days.days))
    print(result)


count_between(input())

count_between('05.10.2021 06.10.2021 07.10.2021 08.10.2021 09.10.2021')
count_between('06.10.2021 05.09.2021 08.10.2021 09.10.2021 07.10.2021')
count_between('05.10.2021')