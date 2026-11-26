#!/usr/bin/env python3
"""Scrape repeated items from listing pages into CSV or JSON.

Usage:
  python scripts/scrape.py URL --item CSS --fields JSON [--next CSS@href]
                           [--pages N] [--delay SECONDS] [--out out/data.csv]

Field selectors: "css" takes the element's text, "css@attr" takes an attribute.
An empty css ("@href") reads the attribute from the item element itself.

Requires: pip install requests beautifulsoup4
"""
import argparse
import csv
import json
import os
import sys
import time
from urllib import robotparser
from urllib.parse import urljoin, urlparse

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    sys.exit("Missing packages. Run: pip install requests beautifulsoup4")

USER_AGENT = "tinta-blotter/1.0 (respects robots.txt)"
_robots_cache = {}


def allowed(url):
    """Return True if robots.txt permits fetching url."""
    parts = urlparse(url)
    base = f"{parts.scheme}://{parts.netloc}"
    if base not in _robots_cache:
        rp = robotparser.RobotFileParser(base + "/robots.txt")
        try:
            rp.read()
        except Exception:
            rp = None  # robots.txt unreachable: no rules to follow
        _robots_cache[base] = rp
    rp = _robots_cache[base]
    return True if rp is None else rp.can_fetch(USER_AGENT, url)


def pick(element, selector):
    css, _, attr = selector.partition("@")
    node = element.select_one(css) if css else element
    if node is None:
        return ""
    if attr:
        value = node.get(attr, "")
        return " ".join(value) if isinstance(value, list) else value
    return node.get_text(" ", strip=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("--item", required=True, help="CSS selector matching one item")
    ap.add_argument("--fields", required=True, help='JSON map, e.g. {"title": "h2", "url": "a@href"}')
    ap.add_argument("--next", help="Selector for the next-page link, e.g. 'a.next@href'")
    ap.add_argument("--pages", type=int, default=1, help="Maximum pages to fetch (default 1)")
    # 2 s between requests keeps load on the site low; lower it only with permission.
    ap.add_argument("--delay", type=float, default=2.0, help="Seconds between requests (default 2)")
    ap.add_argument("--out", default="out/data.csv", help="Output .csv or .json path")
    args = ap.parse_args()

    try:
        fields = json.loads(args.fields)
        assert isinstance(fields, dict) and fields
    except (json.JSONDecodeError, AssertionError):
        sys.exit("--fields must be a non-empty JSON object of name -> selector")

    rows, url = [], args.url
    for page in range(1, args.pages + 1):
        if not allowed(url):
            sys.exit(f"robots.txt disallows {url}. Stop and tell the user.")
        try:
            resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=20)
        except requests.RequestException as err:
            print(f"Request failed for {url}: {err}", file=sys.stderr)
            break
        if resp.status_code != 200:
            print(f"HTTP {resp.status_code} for {url}; stopping.", file=sys.stderr)
            break

        soup = BeautifulSoup(resp.text, "html.parser")
        items = soup.select(args.item)
        if not items:
            print(f"Page {page}: no elements matched {args.item!r}. "
                  "Check the selector, or the page may need JavaScript.", file=sys.stderr)
            break

        for item in items:
            row = {}
            for name, sel in fields.items():
                value = pick(item, sel)
                if value and sel.rsplit("@", 1)[-1] in ("href", "src"):
                    value = urljoin(url, value)
                row[name] = value
            rows.append(row)
        print(f"Page {page}: {len(items)} items")

        if not args.next or page == args.pages:
            break
        nxt = pick(soup, args.next)
        if not nxt:
            break
        url = urljoin(url, nxt)
        time.sleep(args.delay)

    if not rows:
        sys.exit("No rows collected.")

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    if args.out.lower().endswith(".json"):
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(rows, f, ensure_ascii=False, indent=2)
    else:
        with open(args.out, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(fields))
            writer.writeheader()
            writer.writerows(rows)

    print(f"\nWrote {len(rows)} rows to {args.out}")
    for name in fields:
        missing = sum(1 for r in rows if not r[name])
        flag = "  <-- check selector" if missing > len(rows) * 0.1 else ""
        print(f"  {name}: {missing} empty{flag}")


if __name__ == "__main__":
    main()
