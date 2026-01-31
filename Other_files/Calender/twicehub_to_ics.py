import requests
from datetime import datetime
import pytz
from pathlib import Path

def get_session_id():
    """Get session ID from Twicehub"""
    url = "https://twicehub.com/ajax"
    response = requests.post(url, data="getID")
    return response.text.strip()

def fetch_schedule(session_id, year, month, artist):
    """Fetch schedule data from Twicehub"""
    url = "https://twicehub.com/emit"
    payload = {
        "value_route": "emit",
        "value_message": [session_id, str(year), f"{month:02d}", artist]
    }
    response = requests.post(url, json=payload)
    return response.json()

def parse_datetime_to_utc(dt_string):
    """
    Parse datetime string and convert to UTC
    Input format: "2026-01-10T13:00:00"
    Assumes the time is in the local timezone of the event
    """
    # Parse the datetime string
    dt = datetime.fromisoformat(dt_string)
    
    # For simplicity, we'll assume times are in KST (Korea Standard Time)
    # You can modify this based on the actual timezone of events
    kst = pytz.timezone('Asia/Seoul')
    dt_kst = kst.localize(dt)
    
    # Convert to UTC
    dt_utc = dt_kst.astimezone(pytz.UTC)
    
    return dt_utc

def create_ics_event(event, timezone='Asia/Seoul'):
    """Create an ICS event string from event data"""
    title = event.get('title', 'No Title')
    start_str = event.get('start', '')
    event_id = event.get('id', 'no-id')
    
    if not start_str:
        return None
    
    # Parse and convert to UTC
    try:
        # Try to determine timezone from event data
        # For now, using KST as default
        dt = datetime.fromisoformat(start_str)
        tz = pytz.timezone(timezone)
        dt_local = tz.localize(dt)
        dt_utc = dt_local.astimezone(pytz.UTC)
        
        # End time is start + 3 hours (adjust as needed)
        from datetime import timedelta
        dt_end_utc = dt_utc + timedelta(hours=3)
        
        # Format for ICS (YYYYMMDDTHHMMSSZ format)
        dtstart = dt_utc.strftime('%Y%m%dT%H%M%SZ')
        dtend = dt_end_utc.strftime('%Y%m%dT%H%M%SZ')
        dtstamp = datetime.now(pytz.UTC).strftime('%Y%m%dT%H%M%SZ')
        
        ics_event = f"""BEGIN:VEVENT
DTSTART:{dtstart}
DTEND:{dtend}
DTSTAMP:{dtstamp}
UID:{event_id}@twicehub
SUMMARY:{title}
DESCRIPTION:Source: Twicehub
END:VEVENT
"""
        return ics_event
    except Exception as e:
        print(f"Error parsing event: {title}, {e}")
        return None

def create_ics_file(events, filename, artist_name):
    """Create complete ICS file from events"""
    ics_content = f"""BEGIN:VCALENDAR
                VERSION:2.0
                PRODID:-//Twicehub {artist_name} Schedule//EN
                CALSCALE:GREGORIAN
                METHOD:PUBLISH
                X-WR-CALNAME:{artist_name} Schedule (Twicehub)
                X-WR-TIMEZONE:UTC
                X-WR-CALDESC:Schedule for {artist_name} from Twicehub

                """
    
    # Add all events
    for event in events:
        ics_event = create_ics_event(event)
        if ics_event:
            ics_content += ics_event + "\n"
    
    ics_content += "END:VCALENDAR\n"
    print(ics_content)
    # Write to file
    # with open(filename, 'w', encoding='utf-8') as f:
    #     f.write(ics_content)
    
    print(f"✅ Created ICS file: {filename}")
    print(f"   Total events: {len(events)}")

def fetch_year_schedule(artist, year, start_month=1, end_month=12):
    """Fetch schedule for entire year (or range of months)"""
    print(f"Fetching schedule for {artist} ({year})...")
    
    all_events = []
    
    # Get session ID once
    session_id = get_session_id()
    print(f"✓ Got session ID: {session_id}")
    
    # Fetch each month
    for month in range(start_month, end_month + 1):
        print(f"  Fetching month {month:02d}...", end=" ")
        try:
            data = fetch_schedule(session_id, year, month, artist)
            
            # Extract events from response
            if 'result' in data:
                events = data['result']
                all_events.extend(events)
                print(f"✓ Found {len(events)} events")
            else:
                print("⚠ No events")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    return all_events

def main():
    # Configuration
    ARTIST = "IVE"  # Change this for different artists: "nmixx", "itzy", etc.
    YEAR = 2026
    START_MONTH = 1
    END_MONTH = 6  # Fetch Jan-Jun 2026
    
    OUTPUT_DIR = Path(__file__).resolve().parent
    OUTPUT_FILE = OUTPUT_DIR / f"{ARTIST}_schedule_{YEAR}.ics"
    
    # Fetch schedule
    events = fetch_year_schedule(ARTIST, YEAR, START_MONTH, END_MONTH)
    
    if events:
        # Create ICS file
        create_ics_file(events, OUTPUT_FILE, ARTIST.upper())
        print(f"\n🎉 Done! Import {OUTPUT_FILE} to your calendar app")
    else:
        print("\n⚠ No events found")

if __name__ == "__main__":
    main()
