from datetime import datetime, timezone
import pytest
from forex_agent.data.validation import check_freshness, validate_rates

def bar(t=1000, o=1.1, h=1.2, l=1.0, c=1.15, v=10):
    return {"time": t, "open": o, "high": h, "low": l, "close": c, "tick_volume": v}

def test_valid_rates_are_normalized():
    assert len(validate_rates([bar(), bar(t=1060)])) == 2

def test_rejects_duplicate_timestamps():
    with pytest.raises(ValueError, match="strictly increasing"):
        validate_rates([bar(), bar()])

def test_rejects_invalid_ohlc():
    with pytest.raises(ValueError, match="inconsistent"):
        validate_rates([bar(h=1.12)])

def test_rejects_empty_rates():
    with pytest.raises(ValueError, match="no bars"):
        validate_rates([])

def test_stale_data_is_rejected():
    with pytest.raises(ValueError, match="stale"):
        check_freshness(1000, 10, datetime.fromtimestamp(5000, timezone.utc))

def test_fresh_data_passes():
    check_freshness(1000, 10, datetime.fromtimestamp(1060, timezone.utc))
