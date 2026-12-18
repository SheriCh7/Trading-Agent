import pytest
from forex_agent.backtest import run_backtest

def make_bars(closes):
    return [{"time": i * 900, "open": close, "close": close}
            for i, close in enumerate(closes, start=1)]

def test_backtest_requires_minimum_bars():
    with pytest.raises(ValueError, match="three bars"):
        run_backtest(make_bars([1.0, 1.1]))

def test_backtest_rejects_negative_costs():
    with pytest.raises(ValueError, match="spread_price"):
        run_backtest(make_bars([1.0, 1.1, 1.2]), spread_price=-0.1)

def test_backtest_rejects_non_chronological_data():
    bars = make_bars([1.0, 1.1, 1.2])
    bars[2]["time"] = bars[1]["time"]
    with pytest.raises(ValueError, match="strictly increasing"):
        run_backtest(bars)

def test_backtest_returns_report_without_signals():
    bars = make_bars([1.0 + i * 0.001 for i in range(100)])
    report = run_backtest(bars, fast_period=5, slow_period=10, rsi_period=5)
    assert report["summary"]["trade_count"] == 0
    assert report["summary"]["net_pnl"] == 0.0


def test_backtest_uses_entry_and_exit_historical_spreads():
    bars = make_bars([1.0 + i * 0.001 for i in range(100)])
    spreads = [0.0001] * len(bars)
    report = run_backtest(
        bars, fast_period=5, slow_period=10, rsi_period=5,
        spread_prices=spreads,
    )
    assert report["summary"]["spread_model"] == "per_bar"


def test_backtest_rejects_spread_length_mismatch():
    bars = make_bars([1.0 + i * 0.001 for i in range(100)])
    with pytest.raises(ValueError, match="length must match"):
        run_backtest(bars, spread_prices=[0.0001])


def test_backtest_rejects_negative_historical_spread():
    bars = make_bars([1.0 + i * 0.001 for i in range(100)])
    spreads = [0.0001] * len(bars)
    spreads[5] = -0.0001
    with pytest.raises(ValueError, match="Invalid spread"):
        run_backtest(bars, spread_prices=spreads)
