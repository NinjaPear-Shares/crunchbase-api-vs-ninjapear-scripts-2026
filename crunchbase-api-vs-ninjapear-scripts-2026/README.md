# crunchbase-api-vs-ninjapear-scripts-2026

Runnable sample scripts for the article "Crunchbase API: Ultimate Guide + Code + Pricing (2026)".

## What this repo contains

- `crm-enrichment/`: basic org enrichment with Crunchbase and company enrichment with NinjaPear
- `prospect-list-building/`: organization search patterns and adjacent NinjaPear discovery workflows
- `investor-research/`: funding and investor lookups
- `account-research/`: pre-meeting workflows
- `watchlists-monitoring/`: monitoring workflow examples
- `customer-facing-products/`: examples and licensing caveat notes

## Important caveats

1. Crunchbase Basic is **not** the same thing as full Crunchbase API access.
2. Per Crunchbase docs, full API access requires an **Enterprise or Applications License**.
3. These examples are intentionally short and conservative. They show request shapes, not a full production client.
4. Some Crunchbase examples require access beyond Basic.
5. NinjaPear examples use public docs and public endpoint shapes only.

## Setup

### Python

These scripts use inline PEP 723 dependencies where needed, so you can run them with:

```bash
uv run path/to/script.py
```

Or install requests globally and run with Python.

### Environment variables

Set whichever key you have:

```bash
export CRUNCHBASE_API_KEY="your_key_here"
export NINJAPEAR_API_KEY="your_key_here"
```

## Workflow matrix

| Workflow | Crunchbase access need | NinjaPear access need | Best fit |
|---|---|---|---|
| CRM enrichment | Basic can cover starter org lookups | Self-serve | Both work |
| Prospect list building | Basic for org search, more depth may need full license | Self-serve | Depends on whether you need startup discovery or GTM actionability |
| Investor research | Full value usually needs full API cards/search scope | Self-serve | Crunchbase wins on depth |
| Account research | Basic works for profile context | Self-serve | NinjaPear stronger for live GTM context |
| Watchlists / monitoring | Repeated lookups, not a true monitoring product from public docs | Self-serve | NinjaPear |
| Customer-facing product | Licensing review required | Internal-use API terms review required | Depends on rights and product shape |

## Source-backed facts used in this repo

- Crunchbase API is a read-only REST API.
- Crunchbase docs say full API access requires an Enterprise or Applications License.
- Crunchbase Basic exposes 3 endpoints: Organization Search, Organization Entity Lookup, and Autocomplete.
- Crunchbase docs cite a rate limit of 200 calls/minute.
- NinjaPear pricing page shows a 3-day free trial with 10 credits and PAYG credits valid for 18 months.
- NinjaPear public pricing explicitly shows Customer Listing at 1 credit per request + 2 credits per customer returned.

## License

MIT for the example code in this repo only. Vendor APIs and vendor terms still apply.