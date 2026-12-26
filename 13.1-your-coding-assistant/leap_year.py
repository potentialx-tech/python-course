# Return True if the year is a leap year
def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


for year in [2023, 2024, 1900, 2000]:
    print(year, is_leap_year(year))
