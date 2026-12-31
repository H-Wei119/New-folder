def isleap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

def daysinmonth(year, month):
    if month == 2:
        return 29 if isleap(year) else 28
    if month in (4, 6, 9, 11):
        return 30
    return 31

def validdate():
    while True:
        try:
            year = int(input("Enter year (YYYY): "))
            month = int(input("Enter month (1-12): "))
            day = int(input("Enter day (1-31): "))

            if month < 1 or month > 12:
                print("Invalid month. Please enter a value between 1 and 12.")
                continue

            if day < 1 or day > daysinmonth(year, month):
                print(f"Invalid day for the given month. Please enter a value between 1 and {daysinmonth(year, month)}.")
                continue

            return year, month, day
        except ValueError:
            print("Invalid input. Please enter valid year, month, and day.")
    