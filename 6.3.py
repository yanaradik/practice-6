def magic_date(day, month, year):
    if day * month == year % 100:
        return True
    else:
        return False

day = int(input("День: "))
month = int(input("Месяц: "))
year = int(input("Год: "))

if magic_date(day, month, year):
    print("Дата магическая")
else:
    print("Дата не магическая")