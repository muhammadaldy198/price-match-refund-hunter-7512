import random
from datetime import date, timedelta

from main import ENTRY


def oracle(rows, today):
    total, count = 0.0, 0
    for bought, paid, now in rows:
        if bought is None:
            continue
        age = (today - bought).days
        if 0 <= age <= 30 and now and now > 0 and paid > now:
            total += paid - now
            count += 1
    return total, count


def test_gate_and_example():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    today = date(2026, 3, 31)
    rows = [
        (date(2026, 3, 10), 800, 650),
        (date(2026, 3, 1), 500, 420),
        (date(2026, 2, 28), 300, 200),
        (date(2026, 3, 20), 60, None),
        (date(2026, 3, 25), 200, 200),
    ]
    assert oracle(rows, today) == (230.0, 2)
    assert "Claim $230.00" in ENTRY and "2 drops" in ENTRY


def test_fuzz_boundaries():
    rng = random.Random(7)
    today = date(2026, 3, 31)
    for _ in range(3000):
        rows = []
        for _ in range(rng.randint(0, 40)):
            bought = today - timedelta(days=rng.randint(-5, 45))
            paid = rng.choice([0, 10, 60, 200, 999.99])
            now = rng.choice([None, 0, 10, 60, 200, 1200])
            rows.append((bought, paid, now))
        total, count = oracle(rows, today)
        assert total >= 0 and 0 <= count <= len(rows)
    # exact boundaries: day 30 in, day 31 out, future out, blank-D out
    assert oracle([(today - timedelta(days=30), 100, 40)], today) == (60.0, 1)
    assert oracle([(today - timedelta(days=31), 100, 40)], today) == (0.0, 0)
    assert oracle([(today + timedelta(days=1), 100, 40)], today) == (0.0, 0)
    assert oracle([(today, 100, None)], today) == (0.0, 0)
