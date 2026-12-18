import pytest
from forex_agent.strategy import ema, generate_signals, rsi

def test_ema_seed_and_smoothing():
    values = ema([1, 2, 3, 4, 5], 3)
    assert values[:2] == [None, None]
    assert values[2] == pytest.approx(2.0)
    assert values[3] == pytest.approx(3.0)

def test_rsi_is_bounded_and_handles_rising_prices():
    values = rsi(list(range(1, 20)), 14)
    assert values[13] is None
    assert values[14] == 100.0

def test_rsi_rejects_invalid_period():
    with pytest.raises(ValueError, match="positive"):
        rsi([1, 2], 0)

def test_strategy_requires_fast_period_below_slow():
    with pytest.raises(ValueError, match="fast_period"):
        generate_signals([], fast_period=50, slow_period=20)

def test_signals_have_neutral_warmup():
    bars = [{"time": i, "close": 1.0 + i * 0.001} for i in range(1, 80)]
    signals = generate_signals(bars, fast_period=5, slow_period=10, rsi_period=5)
    assert len(signals) == len(bars)
    assert all(item["signal"] == 0 for item in signals)
