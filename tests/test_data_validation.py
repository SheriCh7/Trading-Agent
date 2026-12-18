from datetime import datetime, timezone

import pytest

from forex_agent.data.validation import check_freshness, validate_rates


def bar(t=1000, o=1.1, h=1.2, l=1.0, c=1.15, v=10, **extra):
    return {
        "time": t,
        "open": o,
        "high": h,
        "low": l,
        "close": c,
        "tick_volume": v,
        **extra,
    }


def test_valid_rates_are_normalized():
    result = validate_rates([bar(spread=6), bar(t=1060, spread=7)])
    assert len(result) == 2
    assert result[0]["spread"] == 6


def test_rejects_duplicate_timestamps():
    with pytest.raises(ValueError, match="strictly increasing"):
        validate_rates([bar(), bar()])


def test_rejects_invalid_ohlc():
    with pytest.raises(ValueError, match="inconsistent"):
        validate_rates([bar(h=1.12)])


def test_rejects_empty_rates():
    with pytest.raises(ValueError, match="no bars"):
        validate_rates([])


def test_rejects_negative_tick_volume():
    with pytest.raises(ValueError, match="negative tick volume"):
        validate_rates([bar(v=-1)])


@pytest.mark.parametrize("field", ["spread", "real_volume"])
def test_rejects_negative_optional_market_fields(field):
    with pytest.raises(ValueError, match=f"negative {field}"):
        validate_rates([bar(**{field: -1})])


def test_rejects_non_numeric_market_values():
    with pytest.raises(ValueError, match="non-numeric"):
        validate_rates([bar(c="not-a-price")])


def test_stale_data_is_rejected():
    with pytest.raises(ValueError, match="stale"):
        check_freshness(1000, 10, datetime.fromtimestamp(5000, timezone.utc))


def test_fresh_data_passes():
    check_freshness(1000, 10, datetime.fromtimestamp(1060, timezone.utc))


def test_naive_datetime_is_rejected():
    with pytest.raises(ValueError, match="timezone-aware"):
        check_freshness(1000, 10, datetime(1970, 1, 1, 0, 20))


def test_non_positive_freshness_limit_is_rejected():
    with pytest.raises(ValueError, match="positive"):
        check_freshness(1000, 0, datetime.fromtimestamp(1000, timezone.utc))
