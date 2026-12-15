"""CLI for fin-subscription-prorate."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .core import prorate_change


def build_parser():
    p = argparse.ArgumentParser(
        prog="fin-subscription-prorate", description="Compute mid-cycle subscription proration."
    )
    p.add_argument("--old-price", type=float, required=True)
    p.add_argument("--new-price", type=float, required=True)
    p.add_argument("--period-start", required=True)
    p.add_argument("--period-end", required=True)
    p.add_argument("--change-date", required=True)
    p.add_argument("--old-seats", type=int, default=1)
    p.add_argument("--new-seats", type=int, default=None)
    p.add_argument("--trial-days", type=int, default=0)
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        result = prorate_change(
            args.old_price,
            args.new_price,
            args.period_start,
            args.period_end,
            args.change_date,
            old_seats=args.old_seats,
            new_seats=args.new_seats,
            trial_days=args.trial_days,
        )
        print(
            json.dumps(result, indent=2)
            if args.json
            else f"credit={result['credit']} charge={result['charge']} net_due={result['net_due']}"
        )
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
