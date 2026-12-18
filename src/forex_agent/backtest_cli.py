"""Run a read-only historical backtest using closed bars from MT5 demo terminal."""
from __future__ import annotations
import argparse
import json
import logging
from datetime import datetime, timezone
from pathlib import Path

from .backtest import run_backtest
from .config import load_config
from .data.mt5_reader import MT5ReadOnlyClient


def main() -> None:
    parser = argparse.ArgumentParser(description="Read-only Exness MT5 historical strategy backtest")
    parser.add_argument("--config", default="config.local.toml")
    parser.add_argument("--symbol", help="Must be one of the symbols configured in the TOML file.")
    parser.add_argument("--bars", type=int, default=5000, help="Number of MT5 bars to request; default 5000.")
    parser.add_argument("--slippage-price-per-side", type=float, default=0.0)
    parser.add_argument("--commission-per-unit-per-side", type=float, default=0.0)
    parser.add_argument("--units", type=float, default=1.0, help="Abstract research units, not MT5 lots.")
    parser.add_argument("--output", help="JSON report path; default reports/backtest_SYMBOL_TIMEFRAME.json.")
    args = parser.parse_args()

    config = load_config(args.config)
    symbol = args.symbol or config.mt5.symbols[0]
    if symbol not in config.mt5.symbols:
        parser.error(f"{symbol} is not in configured symbols: {', '.join(config.mt5.symbols)}")
    if args.bars < 100:
        parser.error("--bars must be at least 100 to warm up EMA 50 and RSI 14.")
    logging.basicConfig(
        level=getattr(logging, config.log_level, logging.INFO),
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )

    with MT5ReadOnlyClient(config.mt5.terminal_path, config.mt5.expected_broker) as client:
        client.connect()  # Enforces verified DEMO account; no order methods are called.
        bars = client.fetch_bars(
            symbol, config.mt5.timeframe, args.bars, config.mt5.max_bar_age_minutes
        )
        info = client.mt5.symbol_info(symbol)
        if info is None or float(getattr(info, "point", 0.0)) <= 0:
            raise RuntimeError(f"Could not verify MT5 point size for {symbol}: {client.mt5.last_error()}")
        point = float(info.point)
        if any("spread" not in bar for bar in bars):
            raise RuntimeError("MT5 historical bars lack spread points; refusing a cost-free backtest.")
        spread_prices = [int(bar["spread"]) * point for bar in bars]
        report = run_backtest(
            bars,
            spread_prices=spread_prices,
            slippage_price_per_side=args.slippage_price_per_side,
            commission_per_unit_per_side=args.commission_per_unit_per_side,
            units=args.units,
        )

    report["metadata"] = {
        "symbol": symbol,
        "timeframe": config.mt5.timeframe,
        "closed_bars": len(bars),
        "first_closed_bar_utc": datetime.fromtimestamp(bars[0]["time"], timezone.utc).isoformat(),
        "last_closed_bar_utc": datetime.fromtimestamp(bars[-1]["time"], timezone.utc).isoformat(),
        "mt5_point_size": point,
        "spread_source": "MT5 historical bar spread points multiplied by symbol point size",
        "strategy": "EMA 20/50 crossover + Wilder RSI 14 confirmation",
        "account_mode": "DEMO verified; report only, no order execution",
    }
    output = Path(args.output) if args.output else Path("reports") / f"backtest_{symbol}_{config.mt5.timeframe}.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({"report_path": str(output), "metadata": report["metadata"],
                      "summary": report["summary"]}, indent=2))


if __name__ == "__main__":
    main()
