# Python already has the rule: calendar.isleap
import calendar

for year in [2023, 2024, 1900, 2000]:
    print(year, calendar.isleap(year))
