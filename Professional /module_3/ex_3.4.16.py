from datetime import datetime

def common_sec(time_s: str):
    time_ = datetime.strptime(time_s, '%H:%M:%S')
    time_start = datetime(year=1900, month=1, day=1, hour=0, minute=0, second=0)
    result = (time_ -  time_start).total_seconds()
    print(int(result))

common_sec(input())

a = '12:12:12'
common_sec(a)
