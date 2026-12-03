import urllib.request
import re

FEED_URLS = [
    "https://ical.sportsengine.com/v3/calendar/ical?team_ids=11f04b8f-c4b3-01f0-844b-aea6954eb597&v=1781572083799",
    "https://ical.sportsengine.com/v3/calendar/ical?team_ids=11f1804e-a781-aee8-a8b5-e6d3c14ef05e&v=1786898294589",
    "https://www.crusadersyouthhockey.org/team/221518/ical",
    "https://ical-cdn.teamsnap.com/team_schedule/bb5d1b56-8f8f-4c39-9d46-7abcda97b881.ics",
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