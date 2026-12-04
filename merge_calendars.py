import urllib.request
import re

FEED_URLS = [
    # Assabet 14U Major 2
    "https://ical.sportsengine.com/v3/calendar/ical?team_ids=11f04b8f-c4b3-01f0-844b-aea6954eb597&v=1781572083799" , 
    # 14U ABCC Girls
    "https://ical.sportsengine.com/v3/calendar/ical?team_ids=11f1804e-a781-aee8-a8b5-e6d3c14ef05e&v=1786898294589" , 
    # Crusaders 14U Black 
    "https://www.crusadersyouthhockey.org/team/221518/ical" ,
    # Northstars 2013 Barrows
    "https://ical-cdn.teamsnap.com/team_schedule/bb5d1b56-8f8f-4c39-9d46-7abcda97b881.ics",
    # Stars 14U Premier 
    "https://api.team-manager.gc.com/ics-calendar-documents/user/b2b01bd3-85cc-4eac-b74e-aa8db39f93fa.ics?teamId=10d65469-07fe-43af-995a-3844b0b0458a&token=9b4d15eca8bfcad7cfcf33220f7f9e0af9cf70dce7d7d6272d1a6ceb92d6a309", 
    # Stars HS
    "https://fathership.statstak.io/api/1.1/wf/user_calendar?user=1782766625883x267982816720408350&token=NMZzX1ggyaO03TDsySfFFnQ8VLYNrmtp7lEGkp8wZoQvnqrJeQpgRcnYMaOxAnJKigguZjIEtcqhJZCETxgSfyqR3X7KJPvsPxy3TLIpDrwp2QzNS1DjY9KSkqICC", 
    # Adam Hockey
    "https://accounts.crossbar.org/calendar/ical/77226?member=Adam&type=all",
]

HEADER = "\r\n".join([
    "BEGIN:VCALENDAR",
    "VERSION:2.0",
    "PRODID:-//Family Sports Merger//EN",
    "CALSCALE:GREGORIAN",
    "METHOD:PUBLISH",
    "X-WR-CALNAME:Family Sports Schedule",
])

events = []

for idx, url in enumerate(FEED_URLS):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read().decode("utf-8", errors="replace")
        # Normalize line endings
        text = raw.replace("\r\n", "\n").replace("\r", "\n")
        found = re.findall(r"BEGIN:VEVENT.*?END:VEVENT", text, flags=re.DOTALL)
        for ev in found:
            # Ensure UIDs don't collide across different providers
            ev = re.sub(r"^UID:(.*)$", rf"UID:feed{idx}-\1", ev, flags=re.MULTILINE)
            events.append("\r\n".join(ev.split("\n")))

output = HEADER + "\r\n" + "\r\n".join(events) + "\r\nEND:VCALENDAR\r\n"

with open("family-sports.ics", "w", encoding="utf-8", newline="") as f:
    f.write(output)
