---
name: blotter-web-scraper
description: Extracts structured data such as products, prices, listings and articles from websites into CSV or JSON, with robots.txt checks and rate limiting. Use when the user asks to scrape, crawl, collect, harvest or extract data from web pages.
---

# Blotter: web data scraping

## Before scraping
1. Look for an official API or a data export first. If one exists, use it and stop here.
2. Read the site's terms. If they forbid scraping, tell the user and stop.
3. Never collect personal data (names, emails, phone numbers of private people) unless the user has a clear, lawful reason.

## Workflow
1. **Inspect.** Fetch one page and find the CSS selector for one item (one product card, one row) and for each field inside it.
2. **Dry run.** Scrape one page and show the first 5 rows to the user.
3. **Full run.** Add pagination once the fields are right:
   ```bash
   python scripts/scrape.py "https://example.com/list" --item ".card" \
     --fields '{"title": "h2", "price": ".price", "url": "a@href"}' \
     --next "a.next@href" --pages 10 --out out/data.csv
   ```
4. **Validate.** The script prints how many values each field is missing. If a field is empty in more than 10% of rows, fix its selector and run again.

Field syntax: `"css"` takes the element's text; `"css@attr"` takes an attribute (`a@href`, `img@src`). Relative links are made absolute.

## JavaScript-rendered pages
If the page HTML has no items but the browser shows them, the content is loaded by JavaScript. First check the browser's network tab for a JSON endpoint and request that directly. Only if there is none, use Playwright (`pip install playwright && playwright install chromium`) to render the page before parsing.

## Site notes
Selectors and quirks for sites scraped before are in [reference/sites.md](reference/sites.md). Read only the entry for the current site. Add an entry after each new site.
