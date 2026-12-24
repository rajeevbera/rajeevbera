from pathlib import Path
import html
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET

channel = "UCEyrk1TZm0rrcs5sAhuiFmQ"
if len(sys.argv) > 1:
    feed = Path(sys.argv[1]).read_bytes()
else:
    url = "https://www.youtube.com/feeds/videos.xml?channel_id=" + channel
    with urllib.request.urlopen(url, timeout=25) as response:
        feed = response.read(3000000)

items = {}
for entry in ET.fromstring(feed).findall("{*}entry"):
    key = entry.findtext("{*}videoId", "")
    title = " ".join(entry.findtext("{*}title", "").split())
    if entry.findtext("{*}channelId") != channel or not re.fullmatch(r"[A-Za-z0-9_-]{11}", key) or not title:
        continue
    items[key] = (entry.findtext("{*}published", ""), title)
if not items:
    raise SystemExit("No valid videos. Keeping the existing list.")
lines = []
for key in sorted(items, key=lambda k: items[k][0], reverse=True)[:5]:
    _, title = items[key]
    label = html.escape(title).replace("[", "&#91;").replace("]", "&#93;")
    lines.append(f'- <a href="https://www.youtube.com/watch?v={key}">{label}</a>')
path = Path("README.md")
text = path.read_text(encoding="utf-8")
start, end = "<!-- VIDEOS:START -->", "<!-- VIDEOS:END -->"
if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
    raise SystemExit("Restore the two video markers first.")
new = text.split(start)[0] + start + "\n" + "\n".join(lines) + "\n" + end + text.split(end)[1]
if new != text:
    path.write_text(new, encoding="utf-8")
