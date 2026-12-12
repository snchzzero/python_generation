from datetime import datetime
from typing import Optional

file_path = 'diary.txt'

def get_date(line: str) -> Optional[datetime]:
    try:
        date_time = datetime.strptime(line.strip(), '%d.%m.%Y; %H:%M')
        return date_time
    except ValueError:
        return None

def handler_result(dates: list, result_dict: dict):
    for date in dates:
        #print(result_dict[date])
        result_date = result_dict[date][0].strip()
        print(result_date)
        if date != dates[-1]:
            result_text = ''.join(result_dict[date][1:])
            print(result_text.strip())
            print()
        else:
            result_dict[date][-1] = result_dict[date][-1].replace('\n', '')
            #print('----1', result_dict[date][-1])
            result_text = ''.join(result_dict[date][1:])
            #print(result_dict[date])
            print(result_text.strip())


def cosmo_book():
    result_dict = {}

    with open(file_path, 'r') as file:
        date = None
        for line in file:

            if not date:
                date = get_date(line)
                result_dict[date] = []

            if line == '\n':
                date = None
                continue

            result_dict[date].append(line)

        dates = list(result_dict.keys())
        dates.sort(reverse=False)

        handler_result(dates, result_dict)

cosmo_book()