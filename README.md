# Real Estate Tools

Small, dependency-free Python calculators for Boston-area home buyers,
written by Muse for Jie Lin (Space Realty).

- `monthly_payment()` — estimate monthly PITI (principal, interest, tax, insurance)
- `price_per_sqft()` — price per square foot
- `cma_range()` — low / median / high $/sqft from comparable sales

Run the demo:

```bash
python3 real_estate_tools.py
```

## Listing watcher

`listing_watcher.py` watches public RSS/Atom listing feeds for new homes
in Quincy / Weymouth / Braintree and prints each match only once
(dedup via `seen_listings.json`).

```bash
python3 listing_watcher.py sample_feed.xml
python3 listing_watcher.py https://example.com/listings.rss
```

Only use feeds a site publishes for syndication. Do not point it at
login-only systems (e.g. MLS) or sites that forbid automated access.
