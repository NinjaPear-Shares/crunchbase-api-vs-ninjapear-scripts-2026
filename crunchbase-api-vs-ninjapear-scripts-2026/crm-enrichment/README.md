# CRM enrichment

## Crunchbase

Good for fast company identity lookups, short descriptions, categories, locations, and funding context.

Run:

```bash
uv run crunchbase_example.py
```

Requires:
- `CRUNCHBASE_API_KEY`
- Basic works for organization lookup

## NinjaPear

Good for company details, employee count, and updates when freshness matters.

Run:

```bash
uv run ninjapear_example.py
```

Requires:
- `NINJAPEAR_API_KEY`

## Caveat

Crunchbase helps with static context. It does not, by itself, tell you what changed this week or who buys from the account.