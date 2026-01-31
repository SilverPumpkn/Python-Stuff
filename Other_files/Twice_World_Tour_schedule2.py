from datetime import datetime, timedelta
from icalendar import Calendar, Event
import pytz
import uuid

# Map locations to timezones
timezone_map = {
    "Incheon": "Asia/Seoul",
    "Japan": "Asia/Tokyo",
    "Chicago": "America/Chicago",
    "Macao": "Asia/Macau",
    "Bulacan": "Asia/Manila",
    "Singapore": "Asia/Singapore",
    "Australia": "Australia/Sydney",
    "Kaohsiung": "Asia/Taipei",
    "Hong Kong": "Asia/Hong_Kong",
    "Bangkok": "Asia/Bangkok"
}

# Your tour data
schedule = [
    ("19 July, 2025", "17:00", 'Incheon', "TWICE 'THIS IS FOR' WORLD TOUR in Incheon (Day 1)", "Inspire Arena"),
    ("20 July, 2025", "16:00", 'Incheon', "TWICE 'THIS IS FOR' WORLD TOUR in Incheon (Day 2)", "Inspire Arena"),
    ("26 July, 2025", "17:30", 'Japan', "TWICE 'THIS IS FOR' WORLD TOUR in Japan (Day 1)", "Kyocera Dome Osaka"),
    ("27 July, 2025", "16:30", 'Japan', "TWICE 'THIS IS FOR' WORLD TOUR in Japan (Day 2)", "Kyocera Dome Osaka"),
    ("3 Aug, 2025", "10:30", 'Chicago', "Lollapalooza (Day 3)", "Grant Park"),
    ("23 Aug, 2025", "17:30", 'Japan', "TWICE 'THIS IS FOR' WORLD TOUR in Japan (Day 1)", "Aichi Vantelin Dome Nagoya"),
    ("24 Aug, 2025", "16:30", 'Japan', "TWICE 'THIS IS FOR' WORLD TOUR in Japan (Day 2)", "Aichi Vantelin Dome Nagoya"),
    ("30 Aug, 2025", "17:30", 'Japan', "TWICE 'THIS IS FOR' WORLD TOUR in Japan (Day 1)", "Mizuho PayPay Dome Fukuoka"),
    ("31 Aug, 2025", "16:00", 'Japan', "TWICE 'THIS IS FOR' WORLD TOUR in Japan (Day 2)", "Mizuho PayPay Dome Fukuoka"),
    ("16 Sep, 2025", "18:30", 'Japan', "TWICE 'THIS IS FOR' WORLD TOUR in Japan (Day 1)", "Tokyo Dome"),
    ("17 Sep, 2025", "18:30", 'Japan', "TWICE 'THIS IS FOR' WORLD TOUR in Japan (Day 2)", "Tokyo Dome"),
    ("27 Sep, 2025", "17:00", 'Macao', "TWICE 'THIS IS FOR' WORLD TOUR in Macao (Day 1)", "The Venetian Arena"),
    ("28 Sep, 2025", "17:00", 'Macao', "TWICE 'THIS IS FOR' WORLD TOUR in Macao (Day 2)", "The Venetian Arena"),
    ("4 Oct, 2025", "17:00", 'Bulacan', "TWICE 'THIS IS FOR' WORLD TOUR in Bulacan", "Philippine Arena"),
    ("11 Oct, 2025", "17:00", 'Singapore', "TWICE 'THIS IS FOR' WORLD TOUR (Day 1)", "Singapore Indoor Stadium"),
    ("12 Oct, 2025", "17:00", 'Singapore', "TWICE 'THIS IS FOR' WORLD TOUR (Day 2)", "Singapore Indoor Stadium"),
    ("1 Nov, 2025", "17:00", 'Australia', "TWICE 'THIS IS FOR' WORLD TOUR in Australia (Day 1)", "Sydney Qudos Bank Arena"),
    ("2 Nov, 2025", "17:00", 'Australia', "TWICE 'THIS IS FOR' WORLD TOUR in Australia (Day 2)", "Sydney Qudos Bank Arena"),
    ("8 Nov, 2025", "17:00", 'Australia', "TWICE 'THIS IS FOR' WORLD TOUR in Australia (Day 1)", "Melbourne Rod Laver Arena"),
    ("9 Nov, 2025", "17:00", 'Australia', "TWICE 'THIS IS FOR' WORLD TOUR in Australia (Day 2)", "Melbourne Rod Laver Arena"),
    ("22 Nov, 2025", "17:00", 'Kaohsiung', "TWICE 'THIS IS FOR' WORLD TOUR", "Kaohsiung National Stadium"),
    ("6 Dec, 2025", "17:00", 'Hong Kong', "TWICE 'THIS IS FOR' WORLD TOUR in Hong Kong", "Kai Tak Stadium"),
    ("13 Dec, 2025", "17:00", 'Bangkok', "TWICE 'THIS IS FOR' WORLD TOUR in Bangkok (Day 1)", "Impact Arena"),
    ("14 Dec, 2025", "17:00", 'Bangkok', "TWICE 'THIS IS FOR' WORLD TOUR in Bangkok (Day 2)", "Impact Arena"),
]

# Initialize calendar
cal = Calendar()
cal.add("prodid", "-//TWICE WORLD TOUR 2025//EN")
cal.add("version", "2.0")
cal.add("calscale", "GREGORIAN")
cal.add("method", "PUBLISH")


for date_str, time_str, city, summary, location in schedule:
    try:
        # Convert to datetime object
        date_obj = datetime.strptime(f"{date_str} {time_str}", "%d %b, %Y %H:%M")
    except ValueError:
        date_obj = datetime.strptime(f"{date_str} {time_str}", "%d %B, %Y %H:%M")
    
    # Get correct timezone
    tz = pytz.timezone(timezone_map.get(city, "UTC"))
    start_dt = tz.localize(date_obj)
    end_dt = start_dt + timedelta(hours=3)

    # Create event
    event = Event()
    event.add("summary", summary)
    event.add("dtstart", start_dt)
    event.add("dtend", end_dt)
    event.add("location", location)
    event.add("description", summary)
    event.add("uid", str(uuid.uuid4()))
    event.add("status", "CONFIRMED")
    cal.add_component(event)

# Write to file
with open("twice_tour.ics", "wb") as f:
    f.write(cal.to_ical())

print("✅ twice_tour.ics file generated!")
