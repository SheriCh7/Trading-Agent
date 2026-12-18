"""Simple chronological backtester for research; it never sends orders."""
from __future__ import annotations
from math import isfinite
from typing import Any, Mapping, Sequence
from .strategy import generate_signals


def run_backtest(
    bars: Sequence[Mapping[str, Any]], *, fast_period: int = 20,
    slow_period: int = 50, rsi_period: int = 14, spread_price: float = 0.0,
    spread_prices: Sequence[float] | None = None,
    slippage_price_per_side: float = 0.0,
    commission_per_unit_per_side: float = 0.0, units: float = 1.0,
) -> dict[str, Any]:
    """Backtest next-open entries/exits with explicit transaction costs.

    spread_price is a constant full bid/ask spread in quote-price units.
    Alternatively spread_prices may supply one full spread per bar, in the
    same units and order as bars. Per-bar spread cost is half the entry spread
    plus half the exit spread. Swaps, financing, gaps, partial fills, margin
    and broker-specific execution rules are not modeled.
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
    if spread_prices is not None and len(spread_prices) != len(bars):
        raise ValueError("spread_prices length must match bars.")
    data = []
    spreads = []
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
        if spread_prices is None:
            spreads.append(float(spread_price))
        else:
            try:
                current_spread = float(spread_prices[index])
            except (TypeError, ValueError, OverflowError) as exc:
                raise ValueError(f"Invalid spread at bar {index}.") from exc
            if not isfinite(current_spread) or current_spread < 0:
                raise ValueError(f"Invalid spread at bar {index}.")
            spreads.append(current_spread)
        previous_time = timestamp

    signals = generate_signals(data, fast_period, slow_period, rsi_period)
    trades, position, entry_price, entry_time, entry_spread = [], 0, 0.0, 0, 0.0

    def close_trade(exit_price: float, exit_time: int, exit_spread: float, reason: str) -> None:
        nonlocal position, entry_price, entry_time, entry_spread
        gross = (exit_price - entry_price) * position * units
        spread_cost = ((entry_spread + exit_spread) / 2.0) * units
        slippage_cost = 2 * slippage_price_per_side * units
        commission_cost = 2 * commission_per_unit_per_side * units
        net = gross - spread_cost - slippage_cost - commission_cost
        trades.append({"direction": "BUY" if position == 1 else "SELL",
            "entry_time": entry_time, "exit_time": exit_time,
            "entry_price": entry_price, "exit_price": exit_price,
            "gross_pnl": gross, "spread_cost": spread_cost,
            "slippage_cost": slippage_cost, "commission_cost": commission_cost,
            "net_pnl": net, "exit_reason": reason})
        position, entry_price, entry_time, entry_spread = 0, 0.0, 0, 0.0

    # A signal on bar i is acted on at bar i+1 open.
    for index in range(len(data) - 1):
        signal, next_bar = int(signals[index]["signal"]), data[index + 1]
        if position and signal == -position:
            close_trade(next_bar["open"], next_bar["time"], spreads[index + 1], "opposite_signal")
        if position == 0 and signal:
            position = signal
            entry_price = next_bar["open"]
            entry_time = next_bar["time"]
            entry_spread = spreads[index + 1]
    if position:
        last = data[-1]
        close_trade(last["close"], last["time"], spreads[-1], "end_of_data")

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
        "spread_model": "per_bar" if spread_prices is not None else "constant",
        "spread_price": float(spread_price) if spread_prices is None else None,
        "slippage_price_per_side": float(slippage_price_per_side),
        "commission_per_unit_per_side": float(commission_per_unit_per_side),
        "note": "Research estimate only; swaps, financing, gaps, margin, partial fills and broker execution rules are not modeled."
    }}
