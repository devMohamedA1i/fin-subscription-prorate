import json

from fin_subscription_prorate import prorate_change, seat_change_delta
from fin_subscription_prorate.cli import main


def test_upgrade_proration():
    result = prorate_change(30, 60, "2026-01-01", "2026-01-31", "2026-01-16")
    assert result["remaining_days"] == 15
    assert result["credit"] == 15.0
    assert result["charge"] == 30.0
    assert result["net_due"] == 15.0


def test_seats_and_trial():
    seats = seat_change_delta(
        10, "2026-01-01", "2026-01-31", "2026-01-16", seats_before=2, seats_after=4
    )
    assert seats["net_due"] == 10.0
    trial = prorate_change(30, 60, "2026-01-01", "2026-01-31", "2026-01-16", trial_days=5)
    assert trial["trial_credit"] == 10.0
    assert trial["charge"] == 20.0


def test_cli(capsys):
    code = main(
        [
            "--old-price",
            "30",
            "--new-price",
            "60",
            "--period-start",
            "2026-01-01",
            "--period-end",
            "2026-01-31",
            "--change-date",
            "2026-01-16",
            "--json",
        ]
    )
    assert code == 0
    assert json.loads(capsys.readouterr().out)["net_due"] == 15.0
