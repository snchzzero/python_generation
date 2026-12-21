from datetime import datetime

def coworkers_(count: str):
    coworkers = {}
    for i in range(0, int(count)):
        data = input().split()
        date = datetime.strptime(data[-1], '%d.%m.%Y')
        if date in coworkers:
            if isinstance(coworkers[date], str):
                coworkers[date] = 2
            elif isinstance(coworkers[date], int):
                coworkers[date] += 1
        else:
            coworkers[date] = ' '.join(data[:-1])
    a = sorted(coworkers)

    print(a[0].strftime('%d.%m.%Y'), coworkers[a[0]])

coworkers_(input())