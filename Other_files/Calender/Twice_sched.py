import configparser
from pathlib import Path
import pandas as pd
import requests
import csv
import json
from datetime import datetime
import pytz
from datetime import timedelta

# file_name = "D:\\SK\\Python\\Other_files\\Calender\\data.json"


def get_schedule():
    """
    Get schedule from Twicehub
    """
    BASE_DIR = Path(__file__).resolve().parent

    config = configparser.ConfigParser()
    config.read(BASE_DIR / "config.ini")


    main_url = config['URL']['Get_ID_Url']
    fetch_data_url = config["URL"]["Get_data_Url"]

    # print(main_url)
    # print(fetch_data_url)
    with open('data.json', 'r', encoding="utf-8") as file:
        data = json.load(file)
    # print(type(data))
    return data

def parse_data(data):
    """
    Parse data for dates and other info
    """
    all_events = []

    events = data.get("result", [])

    for event in events:
        # print(event)

        event_data = {
            "title": event.get("title", "No Title"),
            "start": event.get("start", ""),
            "color": event.get("color",""),
            "id": event.get("id",""),
            "created_at": event.get("created_at",""),
            "last_updated": event.get("last_updated",""),
            "level": event.get("major","")
        }
        # print(event_data)

        if event_data['start']:
            all_events.append(event_data)
        # print(all_events)

    return all_events

def create_ics_event(event, source_timezone='Asia/Seoul'):
    """
    Create ICS event string from event data
    """

    # for event in events:

    title = event['title']
    datetime_string = event['start']
    event_id = event['id']
    
    datetime_string = event['start']

    dt = datetime.fromisoformat(datetime_string)
    tz = pytz.timezone(source_timezone)
    dt_local = tz.localize(dt)
    dt_utc = dt_local.astimezone(pytz.UTC)

    # End time = start time + 3 hours (adjust as needed)
    dt_end_utc = dt_utc + timedelta(hours=3)
    # print(dt_utc)

    # Format for ICS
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
        # print(ics_event)
    return ics_event

def create_ics_file(events, ics_filename, artist):
    """
    Create complete ICS file from events
    """

    # ICS file header
    ics_content = f"""BEGIN:VCALENDAR
                VERSION:2.0
                PRODID:-//Twicehub {artist} Schedule//EN
                CALSCALE:GREGORIAN
                METHOD:PUBLISH
                X-WR-CALNAME:{artist} Schedule
                X-WR-TIMEZONE:UTC

                """
    
    # Add all events
    for i, event in enumerate(events):
        ics_event = create_ics_event(event)
        ics_content += ics_event + "\n"
    
    # ICS file footer
    ics_content += "END:VCALENDAR\n"

    print(ics_content)
    
    # Write to file
    with open(ics_filename, 'w', encoding='utf-8') as f:
        f.write(ics_content)
    
    print(f"✅ Created ICS file: {ics_filename}")
    print(f"   Total events: {len(events)}")

if __name__ == "__main__":

    artist = "twice"  # Change this for different artists: "nmixx", "itzy", etc.
    year = 2026
    start_month = 1
    end_month = 6  # Fetch Jan-Jun 2026
    
    output_dir = Path(__file__).resolve().parent

    ics_filename = output_dir / f"{artist}_schedule_{year}.ics"
    data = get_schedule()
    events = parse_data(data) #list of events
    create_ics_file(events, ics_filename, artist.upper()) #passing list of events
