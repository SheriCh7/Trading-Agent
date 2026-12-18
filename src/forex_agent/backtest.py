"""Simple chronological backtester for research; it never sends orders."""
from __future__ import annotations
from math import isfinite
from typing import Any, Mapping, Sequence
from .strategy import generate_signals

def run_backtest(
    bars: Sequence[Mapping[str, Any]], *, fast_period: int = 20,
    slow_period: int = 50, rsi_period: int = 14, spread_price: float = 0.0,
    slippage_price_per_side: float = 0.0,
    commission_per_unit_per_side: float = 0.0, units: float = 1.0,
) -> dict[str, Any]:
    """Backtest next-open entries/exits with explicit costs.

    spread_price is the full bid/ask spread in quote-price units, not broker
    points. Swaps, financing, gaps, partial fills, margin and execution rules
    are not modeled; results are research estimates, not trade forecasts.
    """
    if len(bars) < 3:
        raise ValueError("At least three bars are required for backtesting.")
    for name, value in (("spread_price", spread_price),
                        ("slippage_price_per_side", slippage_price_per_side),
                        ("commission_per_unit_per_side", commission_per_unit_per_side)):
        if not isfinite(float(value)) or value < 0:
            raise ValueError(f"{name} must be finite and non-negative.")
    if not isfinite(float(units)) or units <= 0:
        raise ValueError("units must be finite and positive.")
    data = []
    previous_time = None
    for index, bar in enumerate(bars):
        try:
            timestamp, op, cl = int(bar["time"]), float(bar["open"]), float(bar["close"])
        except (KeyError, TypeError, ValueError, OverflowError) as exc:
            raise ValueError(f"Bar {index} is missing valid time/open/close data.") from exc
        if previous_time is not None and timestamp <= previous_time:
            raise ValueError("Bar timestamps must be strictly increasing and unique.")
        if not all(isfinite(x) and x > 0 for x in (op, cl)):
            raise ValueError(f"Bar {index} contains invalid prices.")
        data.append({"time": timestamp, "open": op, "close": cl})
        previous_time = timestamp
    signals = generate_signals(data, fast_period, slow_period, rsi_period)
    trades, position, entry_price, entry_time = [], 0, 0.0, 0
    def close_trade(exit_price: float, exit_time: int, reason: str) -> None:
        nonlocal position, entry_price, entry_time
        gross = (exit_price - entry_price) * position * units
        spread_cost = spread_price * units
        slippage_cost = 2 * slippage_price_per_side * units
        commission_cost = 2 * commission_per_unit_per_side * units
        net = gross - spread_cost - slippage_cost - commission_cost
        trades.append({"direction": "BUY" if position == 1 else "SELL",
            "entry_time": entry_time, "exit_time": exit_time,
            "entry_price": entry_price, "exit_price": exit_price,
            "gross_pnl": gross, "spread_cost": spread_cost,
            "slippage_cost": slippage_cost, "commission_cost": commission_cost,
            "net_pnl": net, "exit_reason": reason})
        position, entry_price, entry_time = 0, 0.0, 0
    # A signal on bar i is acted on at bar i+1 open.
    for index in range(len(data) - 1):
        signal, next_bar = int(signals[index]["signal"]), data[index + 1]
        if position and signal == -position:
            close_trade(next_bar["open"], next_bar["time"], "opposite_signal")
        if position == 0 and signal:
            position = signal
            entry_price = next_bar["open"] + (spread_price / 2 + slippage_price_per_side) * position
            entry_time = next_bar["time"]
    if position:
        last = data[-1]
        close_trade(last["close"], last["time"], "end_of_data")
    pnls = [trade["net_pnl"] for trade in trades]
    equity = peak = max_dd = 0.0
    for pnl in pnls:
        equity += pnl
        peak = max(peak, equity)
        max_dd = max(max_dd, peak - equity)
    profit = sum(max(x, 0.0) for x in pnls)
    loss = abs(sum(min(x, 0.0) for x in pnls))
    return {"trades": trades, "summary": {
        "trade_count": len(trades),
        "win_rate_percent": sum(x > 0 for x in pnls) / len(pnls) * 100 if pnls else 0.0,
        "net_pnl": sum(pnls), "gross_profit": profit, "gross_loss": loss,
        "profit_factor": profit / loss if loss else (None if not profit else "infinite"),
        "max_drawdown": max_dd, "units": float(units),
        "spread_price": float(spread_price),
        "slippage_price_per_side": float(slippage_price_per_side),
        "commission_per_unit_per_side": float(commission_per_unit_per_side),
        "note": "Research estimate only; swaps, financing, gaps, margin, partial fills and broker execution rules are not modeled."
    }}
