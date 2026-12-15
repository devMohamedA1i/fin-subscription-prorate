# fin-subscription-prorate

Mid-cycle SaaS upgrade/downgrade and seat-change proration calculator with trial-period credits in Decimal. Written in Python for fintech, ledgers, pricing, and risk mathematics, it runs locally and its test suite is fully testable offline.

## Problem

Plan changes mid-period must credit the unused old plan and charge the new one for exactly the remaining days. This calculator does that per-day math with seat multipliers and trial offsets.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Compute an upgrade:

```bash
fin-subscription-prorate --old-price 30 --new-price 60 --period-start 2026-01-01 --period-end 2026-01-31 --change-date 2026-01-16 --json
```

3. With extra seats and trial:

```bash
fin-subscription-prorate --old-price 30 --new-price 60 --period-start 2026-01-01 --period-end 2026-01-31 --change-date 2026-01-16 --old-seats 2 --new-seats 5 --trial-days 3
```

## Architecture

Daily rates are `price * seats / total_days`; credit and charge use remaining days only. Trial credit offsets the new-plan charge for up to the remaining days. All money rounds half-up to cents.

## Usage

```python
from fin_subscription_prorate import prorate_change

result = prorate_change(30, 60, "2026-01-01", "2026-01-31", "2026-01-16")
print(result["net_due"])
```

CLI flags: `--old-price`, `--new-price`, `--period-start`, `--period-end`, `--change-date`, `--old-seats`, `--new-seats`, `--trial-days`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
