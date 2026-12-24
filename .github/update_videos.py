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
latest = sorted(items, key=lambda k: items[k][0], reverse=True)[:5]
lines = ["<table>"]
for index, key in enumerate(latest):
    title = html.escape(items[key][1])
    featured = index == 0
    if featured or index % 2:
        lines.append("<tr>")
    span = 'colspan="2"' if featured or (index % 2 and index == len(latest) - 1) else 'width="50%"'
    size = "640" if featured else "320"
    thumb = "mqdefault"
    if featured:
        url = f"https://i.ytimg.com/vi/{key}/maxresdefault.jpg"
        try:
            with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=8) as response:
                if response.status == 200:
                    thumb = "maxresdefault"
        except OSError:
            pass  # Some uploads only have standard thumbnails.
    lines.extend([
        f'<td {span} align="center" valign="top">',
        f'<a href="https://www.youtube.com/watch?v={key}">',
        f'<img src="https://i.ytimg.com/vi/{key}/{thumb}.jpg" width="{size}" alt="Watch {title}"><br>',
        f'<strong>{title}</strong></a>',
        '</td>',
    ])
    if index % 2 == 0 or index == len(latest) - 1:
        lines.append("</tr>")
lines.append("</table>")
path = Path("README.md")
text = path.read_text(encoding="utf-8")
start, end = "<!-- VIDEOS:START -->", "<!-- VIDEOS:END -->"
if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
    raise SystemExit("Restore the two video markers first.")
new = text.split(start)[0] + start + "\n" + "\n".join(lines) + "\n" + end + text.split(end)[1]
if new != text:
    path.write_text(new, encoding="utf-8")
