from datetime import datetime, timedelta


def _get_date_times(date: str) -> datetime:
    return datetime.strptime(date, '%d.%m.%Y')


def get_date_times_from_list(dates_list: list) -> set:
    date_times = set()
    for date in dates_list:
        if '-' in date:
            date_start, date_end = date.split('-')
            date_start = _get_date_times(date_start)
            date_end = _get_date_times(date_end)

            next_date = date_start
            date_times.add(next_date)
            while next_date != date_end:
                next_date += timedelta(days=1)
                if next_date != date_end and next_date not in date_times:
                    date_times.add(next_date)
            if date_end not in date_times:
                date_times.add(date_end)
        else:
            date_times.add(_get_date_times(date))
    return date_times


def is_available_date(booked_dates: list, date_for_booking: str):
    date_for_booking = [date_for_booking]
    booked_dates_datatime: set = get_date_times_from_list(booked_dates)
    date_for_booking_datetime: set = get_date_times_from_list(date_for_booking)

    return date_for_booking_datetime.intersection(booked_dates_datatime) == set()



dates = ['01.11.2021', '05.11.2021-09.11.2021', '12.11.2021', '15.11.2021-21.11.2021']
some_date = '12.11.2021'
print(is_available_date(dates, some_date))
