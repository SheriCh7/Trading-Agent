"""Deterministic, dependency-free EMA crossover + RSI research strategy."""
from __future__ import annotations
from math import isfinite
from typing import Any, Mapping, Sequence

def ema(values: Sequence[float], period: int) -> list[float | None]:
    """Return EMA values; entries before the seed window are None."""
    if period < 1:
        raise ValueError("EMA period must be positive.")
    if any(not isfinite(float(value)) for value in values):
        raise ValueError("EMA input contains non-finite values.")
    result: list[float | None] = [None] * len(values)
    if len(values) < period:
        return result
    previous = sum(float(value) for value in values[:period]) / period
    result[period - 1] = previous
    alpha = 2.0 / (period + 1.0)
    for index in range(period, len(values)):
        previous = alpha * float(values[index]) + (1.0 - alpha) * previous
        result[index] = previous
    return result

def rsi(values: Sequence[float], period: int = 14) -> list[float | None]:
    """Wilder RSI; first value is available after period price changes."""
    if period < 1:
        raise ValueError("RSI period must be positive.")
    prices = [float(value) for value in values]
    if any(not isfinite(value) for value in prices):
        raise ValueError("RSI input contains non-finite values.")
    result: list[float | None] = [None] * len(prices)
    if len(prices) <= period:
        return result
    gains = [max(prices[i] - prices[i - 1], 0.0) for i in range(1, len(prices))]
    losses = [max(prices[i - 1] - prices[i], 0.0) for i in range(1, len(prices))]
    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period
    def value(gain: float, loss: float) -> float:
        if loss == 0:
            return 100.0 if gain > 0 else 50.0
        if gain == 0:
            return 0.0
        return 100.0 - 100.0 / (1.0 + gain / loss)
    result[period] = value(avg_gain, avg_loss)
    for index in range(period + 1, len(prices)):
        change_index = index - 1
        avg_gain = (avg_gain * (period - 1) + gains[change_index]) / period
        avg_loss = (avg_loss * (period - 1) + losses[change_index]) / period
        result[index] = value(avg_gain, avg_loss)
    return result

def generate_signals(
    bars: Sequence[Mapping[str, Any]], fast_period: int = 20,
    slow_period: int = 50, rsi_period: int = 14,
    long_rsi_min: float = 50.0, long_rsi_max: float = 70.0,
    short_rsi_min: float = 30.0, short_rsi_max: float = 50.0,
) -> list[dict[str, Any]]:
    """Emit +1/-1 only on confirmed EMA crossovers with RSI confirmation."""
    if fast_period < 1 or slow_period <= fast_period:
        raise ValueError("Require 1 <= fast_period < slow_period.")
    if not (0 <= short_rsi_min <= short_rsi_max <= 100):
        raise ValueError("Invalid short RSI range.")
    if not (0 <= long_rsi_min <= long_rsi_max <= 100):
        raise ValueError("Invalid long RSI range.")
    closes = [float(bar["close"]) for bar in bars]
    if any(not isfinite(value) or value <= 0 for value in closes):
        raise ValueError("Bars contain invalid close prices.")
    fast, slow, momentum = ema(closes, fast_period), ema(closes, slow_period), rsi(closes, rsi_period)
    signals = []
    for index, bar in enumerate(bars):
        direction = 0
        if index > 0 and fast[index] is not None and slow[index] is not None and momentum[index] is not None:
            pf, ps = fast[index - 1], slow[index - 1]
            if pf is not None and ps is not None:
                up = pf <= ps and fast[index] > slow[index]
                down = pf >= ps and fast[index] < slow[index]
                if up and long_rsi_min <= momentum[index] <= long_rsi_max:
                    direction = 1
                elif down and short_rsi_min <= momentum[index] <= short_rsi_max:
                    direction = -1
        signals.append({"time": int(bar["time"]), "signal": direction,
                        "ema_fast": fast[index], "ema_slow": slow[index], "rsi": momentum[index]})
    return signals
