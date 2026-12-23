"""Watch public listing feeds (RSS/Atom) for new homes and print matches.

Usage:
  python3 listing_watcher.py feed1.xml https://example.com/listings.rss

- Only use feeds the site publishes for syndication (RSS/Atom).
  Do not point this at login-only systems (e.g. MLS) or sites that
  forbid automated access in their terms.
- New matches are remembered in seen_listings.json so each home
  is reported only once.
"""
import json, os, re, sys, urllib.request
import xml.etree.ElementTree as ET

# Jie's usual search area / preferences — edit freely.
TOWNS = ["Quincy", "Weymouth", "Braintree"]
KEYWORDS = ["single family", "house", "独栋"]
MAX_PRICE = None  # e.g. 900_000, or None for no cap
SEEN_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "seen_listings.json")


def load_seen():
    try:
        return set(json.load(open(SEEN_FILE)))
    except Exception:
        return set()


def save_seen(seen):
    json.dump(sorted(seen), open(SEEN_FILE, "w"), indent=2)


def fetch(source):
    if source.startswith("http"):
        req = urllib.request.Request(source, headers={"User-Agent": "listing-watcher/1.0"})
        return urllib.request.urlopen(req, timeout=20).read()
    return open(source, "rb").read()


def parse_items(xml_bytes):
    root = ET.fromstring(xml_bytes)
    items = []
    for el in root.iter():
        if el.tag.rsplit("}", 1)[-1] in ("item", "entry"):
            get = lambda name: next(
                (c.text.strip() for c in el
                 if c.tag.rsplit("}", 1)[-1] == name and c.text), "")
            link = get("link")
            if not link:  # Atom: <link href="..."/>
                for c in el:
                    if c.tag.rsplit("}", 1)[-1] == "link" and c.get("href"):
                        link = c.get("href")
            items.append({"title": get("title"), "link": link,
                          "desc": get("description") or get("summary")})
    return items


def price_of(text):
    m = re.search(r"\$\s?([\d,]{5,})", text)
    return int(m.group(1).replace(",", "")) if m else None


def matches(item):
    text = f"{item['title']} {item['desc']}".lower()
    if TOWNS and not any(t.lower() in text for t in TOWNS):
        return False
    if KEYWORDS and not any(k.lower() in text for k in KEYWORDS):
        return False
    p = price_of(text)
    if MAX_PRICE and p and p > MAX_PRICE:
        return False
    return True


def main(sources):
    seen, new = load_seen(), []
    for src in sources:
        try:
            items = parse_items(fetch(src))
        except Exception as e:
            print(f"! could not read {src}: {e}")
            continue
        for item in items:
            key = item["link"] or item["title"]
            if key and key not in seen and matches(item):
                new.append(item)
            if key:
                seen.add(key)
    save_seen(seen)
    if not new:
        print("No new matching listings.")
    for item in new:
        print(f"NEW: {item['title']}\n     {item['link']}")
    return new


if __name__ == "__main__":
    main(sys.argv[1:] or ["sample_feed.xml"])
