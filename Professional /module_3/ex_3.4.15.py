from datetime import datetime, timedelta

def main(date: str):
    date_obj = datetime.strptime(date, '%d.%m.%Y')
    print(
        (date_obj - timedelta(days=1)).strftime('%d.%m.%Y'),
        (date_obj + timedelta(days=1)).strftime('%d.%m.%Y'),
        sep='\n'
    )

main(input())