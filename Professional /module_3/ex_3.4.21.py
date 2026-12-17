from datetime import datetime, timedelta

def fill_up_missing_dates(dates: list) -> list:
    dates_ = sorted([
        datetime.strptime(date, '%d.%m.%Y') for date in dates
    ])
    new_dates = []
    for (index, date) in enumerate(dates_):
        new_dates.append(date)
        if index < len(dates_) - 1:
            next_day = date + timedelta(days=1)
            while next_day < dates_[index + 1]:
                new_dates.append(next_day)
                next_day = next_day + timedelta(days=1)
    return [date.strftime('%d.%m.%Y') for date in new_dates]



print(fill_up_missing_dates(['01.11.2021', '04.11.2021', '09.11.2021', '15.11.2021']))