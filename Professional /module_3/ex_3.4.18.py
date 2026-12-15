from datetime import datetime, timedelta

def num_of_sundays(year: int) -> int:
    year_ = datetime(year, 1, 1)
    total_sundays = 0
    day = year_
    while day.year == year_.year:
        print(day)
        if day.weekday() == 6:
            total_sundays += 1
        day = day + timedelta(days=1)
    return total_sundays



print(num_of_sundays(2021))
#52