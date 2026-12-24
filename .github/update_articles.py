"""Refresh the profile's article section from the public website feed."""
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from html import escape
from pathlib import Path
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET


def recent_articles(feed):
    articles = {}
    now = datetime.now(timezone.utc)
    for item in ET.fromstring(feed).findall("./channel/item"):
        title = " ".join(item.findtext("title", "").split())
        url = urlsplit(item.findtext("link", "").strip())
        if not title or url.scheme != "https" or url.netloc not in {
            "rajeevbera.com", "www.rajeevbera.com"
        } or not url.path.strip("/"):
            continue
        try:
            date = parsedate_to_datetime(item.findtext("pubDate", ""))
        except (TypeError, ValueError, OverflowError):
            continue
        if date.tzinfo is None or date > now:
            continue
        link = "https://rajeevbera.com" + quote(url.path.rstrip("/"), safe="/%-._~")
        if link not in articles or date > articles[link][0]:
            articles[link] = (date, title)
    return sorted(articles.items(), key=lambda entry: entry[1][0], reverse=True)[:10]


def refresh(text, feed):
    start, end = "<!-- ARTICLES:START -->", "<!-- ARTICLES:END -->"
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
        raise ValueError("Restore the two article markers first.")
    posts = recent_articles(feed)
    if not posts:
        print("No published articles in feed. Keeping the current section.")
        return text
    rows = ["<table>", "<tr><th>Published</th><th>Article</th></tr>"]
    for link, (date, title) in posts:
        rows.append(f'<tr><td>{date:%d %b %Y}</td><td><a href="{link}">{escape(title)}</a></td></tr>')
    rows.append("</table>")
    return text.partition(start)[0] + start + "\n" + "\n".join(rows) + "\n" + end + text.partition(end)[2]


if __name__ == "__main__":
    path = Path("README.md")
    text = path.read_text(encoding="utf-8")
    request = Request("https://rajeevbera.com/rss.xml", headers={
        "User-Agent": "RajeevBeraProfile/1.0 (+https://github.com/rajeevbera/rajeevbera)",
        "Accept": "application/rss+xml, application/xml",
    })
    with urlopen(request, timeout=25) as response:
        updated = refresh(text, response.read(5000000))
    if updated != text:
        path.write_text(updated, encoding="utf-8")
