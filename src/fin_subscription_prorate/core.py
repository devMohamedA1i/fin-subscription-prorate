"""SaaS subscription proration for plan/seat changes and trials."""

from __future__ import annotations

from datetime import date
from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")


def _dec(value):
    return Decimal(str(value))


def _money(value):
    return value.quantize(CENT, rounding=ROUND_HALF_UP)


def _to_date(value):
    if isinstance(value, date):
        return value
    return date.fromisoformat(str(value)[:10])


def prorate_change(
    old_price,
    new_price,
    period_start,
    period_end,
    change_date,
    old_seats=1,
    new_seats=None,
    trial_days=0,
):
    start, end, change = _to_date(period_start), _to_date(period_end), _to_date(change_date)
    total_days = (end - start).days
    if total_days <= 0:
        raise ValueError("period_end must be after period_start")
    remaining = max(0, (end - change).days)
    new_seats = old_seats if new_seats is None else int(new_seats)
    old_daily = _dec(old_price) * int(old_seats) / total_days
    new_daily = _dec(new_price) * new_seats / total_days
    credit = _money(old_daily * remaining)
    charge = _money(new_daily * remaining)
    if trial_days:
        trial_credit = _money(new_daily * min(int(trial_days), remaining))
        charge = max(Decimal("0"), charge - trial_credit)
    else:
        trial_credit = Decimal("0.00")
    return {
        "remaining_days": remaining,
        "total_days": total_days,
        "credit": float(credit),
        "trial_credit": float(trial_credit),
        "charge": float(charge),
        "net_due": float(charge - credit),
        "old_daily": float(old_daily),
        "new_daily": float(new_daily),
    }


def seat_change_delta(
    price_per_seat, period_start, period_end, change_date, seats_before, seats_after
):
    return prorate_change(
        price_per_seat,
        price_per_seat,
        period_start,
        period_end,
        change_date,
        old_seats=seats_before,
        new_seats=seats_after,
    )
