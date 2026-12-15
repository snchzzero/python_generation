from datetime import datetime

def timer(time_s: str, expired_sec: str):
    time_new = \
        datetime.fromtimestamp(datetime.strptime(time_s, '%H:%M:%S').timestamp() +
         int(expired_sec))
    print(time_new.time())

timer(input(), input())

timer('13:34:46', '456')