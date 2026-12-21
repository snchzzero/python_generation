from datetime import datetime

def coworkers_(count: str):
    coworkers = {}
    for i in range(0, int(count)):
        data = input().split()
        date = datetime.strptime(data[-1], '%d.%m.%Y')
        if date in coworkers:
                coworkers[date] += 1
        else:
            coworkers[date] = 1
    max_ = max(coworkers.values())
    coworkers_1 = {date: value for date, value in coworkers.items() if value == max_}
    coworkers_1 = dict(sorted(coworkers_1.items(), key=lambda x: x[0], reverse=False))

    for date, value in coworkers_1.items():
        print(date.strftime('%d.%m.%Y'))


coworkers_(input())