from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

# A fixed date, so the example always gives the same result
deadline = datetime(2026, 3, 6, 18, 30)
print(deadline)
print(deadline + timedelta(days=10))
print(deadline.strftime("%m/%d/%Y at %I:%M %p"))

# From text to a date
arrival = datetime.strptime("03/15/2026", "%m/%d/%Y")
print(arrival - deadline)

# Time zones: the same meeting in two cities
chicago = ZoneInfo("America/Chicago")
paris = ZoneInfo("Europe/Paris")
meeting = datetime(2026, 3, 6, 10, 0, tzinfo=chicago)
print(meeting.astimezone(paris))

# The daylight saving trap
new_york = ZoneInfo("America/New_York")
saturday = datetime(2026, 3, 7, 12, 0, tzinfo=new_york)
sunday = datetime(2026, 3, 8, 12, 0, tzinfo=new_york)
print(sunday - saturday)
utc = ZoneInfo("UTC")
print(sunday.astimezone(utc) - saturday.astimezone(utc))
