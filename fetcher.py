import json
import urllib.request
import urllib.parse
from .models import Author, Paper

CROSSREF = "https://api.crossref.org"
HEADERS = {"User-Agent": "CitationFormatter/1.0"}


def _parse_author(auth: dict) -> Author:
    return Author(given=auth.get("given", ""), family=auth.get("family", ""))


def _parse_item(item: dict) -> Paper:
    title = (item.get("title") or [""])[0]
    authors = [_parse_author(a) for a in item.get("author", [])]
    journal = (item.get("container-title") or [""])[0]
    date = item.get("published-print") or item.get("created") or {}
    year = str((date.get("date-parts") or [[None]])[0][0] or "")
    return Paper(
        title=title,
        authors=authors,
        journal=journal,
        year=year,
        volume=item.get("volume"),
        issue=item.get("issue"),
        pages=item.get("page"),
        doi=item.get("DOI"),
        url=item.get("URL"),
    )


def fetch_by_doi(doi: str) -> Paper | None:
    url = f"{CROSSREF}/works/{urllib.parse.quote(doi)}"
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read())
        msg = data.get("message")
        return _parse_item(msg) if msg else None
    except Exception:
        return None


def search_by_title(title: str, rows: int = 5) -> list[Paper]:
    params = urllib.parse.urlencode({"query.title": title, "rows": rows})
    url = f"{CROSSREF}/works?{params}"
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read())
        items = data.get("message", {}).get("items", [])
        return [_parse_item(item) for item in items]
    except Exception:
        return []
