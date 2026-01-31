from datetime import datetime, timedelta
import pandas as pd
from ics import Calendar, Event
import pytz

# schedule data
raw_data = [
    ("19 Jul, 2025", "17:00", "TWICE 'THIS IS FOR' WORLD TOUR in Incheon (day 1)", "Inspire Arena", "Asia/Seoul"),
    ("20 Jul, 2025", "16:00", "TWICE 'THIS IS FOR' WORLD TOUR in Incheon (day 2)", "Inspire Arena", "Asia/Seoul"),
    ("26 Jul, 2025", "17:30", "TWICE 'THIS IS FOR' WORLD TOUR in Japan (day 1)", "Kyocera Dome Osaka", "Asia/Tokyo"),
    ("27 Jul, 2025", "16:30", "TWICE 'THIS IS FOR' WORLD TOUR in Japan (day 2)", "Kyocera Dome Osaka", "Asia/Tokyo"),
    ("3 Aug, 2025", "10:30", "Lollapalooza (day 3)", "Chicago", "America/Chicago"),
    ("23 Aug, 2025", "17:30", "TWICE 'THIS IS FOR' WORLD TOUR in Japan (day 1)", "Aichi Vantelin Dome Nagoya", "Asia/Tokyo"),
    ("24 Aug, 2025", "16:30", "TWICE 'THIS IS FOR' WORLD TOUR in Japan (day 2)", "Aichi Vantelin Dome Nagoya", "Asia/Tokyo"),
    ("30 Aug, 2025", "17:30", "TWICE 'THIS IS FOR' WORLD TOUR in Japan (day 1)", "Mizuho PayPay Dome Fukuoka", "Asia/Tokyo"),
    ("31 Aug, 2025", "16:00", "TWICE 'THIS IS FOR' WORLD TOUR in Japan (day 2)", "Mizuho PayPay Dome Fukuoka", "Asia/Tokyo"),
    ("16 Sep, 2025", "18:30", "TWICE 'THIS IS FOR' WORLD TOUR in Japan (day 1)", "Tokyo Dome", "Asia/Tokyo"),
    ("17 Sep, 2025", "18:30", "TWICE 'THIS IS FOR' WORLD TOUR in Japan (day 2)", "Tokyo Dome", "Asia/Tokyo"),
    ("27 Sep, 2025", "17:00", "TWICE 'THIS IS FOR' WORLD TOUR in Macao (day 1)", "The Venetian Arena", "Asia/Macau"),
    ("28 Sep, 2025", "17:00", "TWICE 'THIS IS FOR' WORLD TOUR in Macao (day 2)", "The Venetian Arena", "Asia/Macau"),
    ("4 Oct, 2025", "17:00", "TWICE 'THIS IS FOR' WORLD TOUR in Bulacan", "Philippine Arena", "Asia/Manila"),
    ("11 Oct, 2025", "17:00", "TWICE 'THIS IS FOR' WORLD TOUR (day 1)", "Singapore Indoor Stadium", "Asia/Singapore"),
    ("12 Oct, 2025", "17:00", "TWICE 'THIS IS FOR' WORLD TOUR (day 2)", "Singapore Indoor Stadium", "Asia/Singapore"),
    ("1 Nov, 2025", "17:00", "TWICE 'THIS IS FOR' WORLD TOUR in Australia (day 1)", "Sydney Qudos Bank Arena", "Australia/Sydney"),
    ("2 Nov, 2025", "17:00", "TWICE 'THIS IS FOR' WORLD TOUR in Australia (day 2)", "Sydney Qudos Bank Arena", "Australia/Sydney"),
    ("8 Nov, 2025", "17:00", "TWICE 'THIS IS FOR' WORLD TOUR in Australia (day 1)", "Melbourne Rod Laver Arena", "Australia/Melbourne"),
    ("9 Nov, 2025", "17:00", "TWICE 'THIS IS FOR' WORLD TOUR in Australia (day 2)", "Melbourne Rod Laver Arena", "Australia/Melbourne"),
    ("22 Nov, 2025", "17:00", "TWICE 'THIS IS FOR' WORLD TOUR", "Kaohsiung National Stadium", "Asia/Taipei"),
    ("6 Dec, 2025", "17:00", "TWICE 'THIS IS FOR' WORLD TOUR in Hong Kong", "Kai Tak Stadium", "Asia/Hong_Kong"),
    ("13 Dec, 2025", "17:00", "TWICE 'THIS IS FOR' WORLD TOUR in Bangkok (day 1)", "Impact Arena", "Asia/Bangkok"),
    ("14 Dec, 2025", "17:00", "TWICE 'THIS IS FOR' WORLD TOUR in Bangkok (day 2)", "Impact Arena", "Asia/Bangkok"),
]

# Create the ICS calendar
calendar = Calendar()

# Populate the events
for date_str, time_str, title, location, timezone_str in raw_data:
    local_tz = pytz.timezone(timezone_str)
    start_dt = local_tz.localize(datetime.strptime(f"{date_str} {time_str}", "%d %b, %Y %H:%M"))
    end_dt = start_dt + timedelta(hours=3)
    
    event = Event()
    event.name = title
    event.begin = start_dt
    event.end = end_dt
    event.location = location
    event.description = f"{title} @ {location}"
    calendar.events.add(event)

# Save the calendar file
ics_path = "D:\SK\Python\TWICE_THIS_IS_FOR_TOUR_2025.ics"
with open(ics_path, 'w', encoding='utf-8') as f:
    f.writelines(calendar)

ics_path
