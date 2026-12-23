from datetime import datetime, timedelta

REALISE_TIME = datetime(2022, 11, 8, 12, 0)

rules_map = {
    '0': 'yellow',
    '1': 'green',
    '2': 'red',
    '3': 'red',
    '4': 'red',
    '5': 'yellow',
    '6': 'yellow',
    '7': 'yellow',
    '8': 'yellow',
    '9': 'yellow',
    '10': 'yellow',
    '11': 'yellow',
    '12': 'yellow',
    '13': 'yellow',
    '14': 'yellow',
    '15': 'yellow',
    '16': 'yellow',
    '17': 'yellow',
    '18': 'yellow',
    '19': 'yellow'
}

def choose_plural(amount: int, declensions: tuple):

    green, red, yellow  = declensions
    declensions_map = {
        'green': green,
        'red': red,
        'yellow': yellow
    }

    rule = ''
    if amount >= 11:
        last_chars = str(amount)[-2:]
        rule = rules_map.get(last_chars, '')
    if not rule:
        last_char = str(amount)[-1]
        rule = rules_map.get(last_char, '')

    result = f'{amount} {declensions_map.get(rule)}'
    return result

def get_minutes(seconds: int):
    minutes = int(seconds // 60)
    if minutes >= 120:
        return 0
    if 60 < minutes < 120:
        return minutes - 60
    if 0 < minutes <= 59:
        return minutes
    else:
        return minutes

def counter_time_realise(date: str):
    date_obj = datetime.strptime(date, '%d.%m.%Y %H:%M')

    delta = REALISE_TIME - date_obj

    DAYS = ('день', 'дня', 'дней')
    HOURS = ('час', 'часа', 'часов')
    MINUTES = ('минута', 'минуты', 'минут')

    hours = int((delta.seconds // 60) / 60)
    minutes = get_minutes(delta.seconds)
    if delta.days > 0:
        word_days = choose_plural(delta.days, DAYS)
        if hours:
            word_hours = choose_plural(hours, HOURS)
            print(f'До выхода курса осталось: {word_days} и {word_hours}')
        else:
            print(f'До выхода курса осталось: {word_days}')
    if delta.days == 0:
        word_hours = choose_plural(hours, HOURS)
        word_minutes = choose_plural(minutes, MINUTES)
        if hours and minutes:
            print(f'До выхода курса осталось: {word_hours} и {word_minutes}')
        if hours and not minutes:
            print(f'До выхода курса осталось: {word_hours}')
        if not hours and minutes:
            print(f'До выхода курса осталось: {word_minutes}')
        if not hours and not minutes:
            print('Курс уже вышел!')
    if delta.days < 0:
        print('Курс уже вышел!')

counter_time_realise(input())

counter_time_realise('08.11.2022 11:58')
print()
counter_time_realise('08.11.2022 11:39')
print()
counter_time_realise('08.11.2022 12:00')
print()
counter_time_realise('14.05.2000 18:43')
print()
counter_time_realise('28.06.2022 17:54')
print()
counter_time_realise('17.12.2021 23:17')
print()
counter_time_realise('06.10.2021 12:35')
print()
counter_time_realise('09.10.2022 12:00')
print()
counter_time_realise('08.11.2022 10:59')
print()
counter_time_realise('07.11.2022 12:00')
print()
counter_time_realise('06.11.2022 11:40')
print()
counter_time_realise('17.10.2022 12:00')
print()
counter_time_realise('18.10.2022 12:00')
print()
counter_time_realise('07.11.2022 15:00')
print()
counter_time_realise('08.11.2022 01:00')
print()
counter_time_realise('08.11.2022 12:15')
print()
counter_time_realise('06.11.2022 12:00')
print()
counter_time_realise('16.11.2021 06:30')
print()
counter_time_realise('06.11.2022 12:00')
print()
counter_time_realise('08.11.2022 10:30')
print()
counter_time_realise('08.11.2022 09:00')
print()
counter_time_realise('08.11.2022 11:40')
