# Site notes

One entry per site. Keep each entry short: selectors, pagination, quirks.

## books.toscrape.com (practice site)
- Item: `article.product_pod`
- Fields: `{"title": "h3 a@title", "price": ".price_color", "stock": ".availability", "url": "h3 a@href"}`
- Next page: `li.next a@href`
- 50 pages. No JavaScript needed.
