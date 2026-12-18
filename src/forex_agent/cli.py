"""CLI for safe, read-only MT5 demo data inspection."""
import argparse
import json
import logging
from datetime import datetime, timezone

from .config import load_config
from .data.mt5_reader import MT5ReadOnlyClient


def main():
    parser = argparse.ArgumentParser(description="Read-only Exness MT5 demo data check")
    parser.add_argument("--config", default="config.local.toml")
    args = parser.parse_args()
    config = load_config(args.config)
    logging.basicConfig(
        level=getattr(logging, config.log_level, logging.INFO),
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )

    with MT5ReadOnlyClient(config.mt5.terminal_path, config.mt5.expected_broker) as client:
        account = client.connect()
        # Account login is an identifier: do not print it in console logs/output.
        safe_account = {key: value for key, value in account.items() if key != "login"}
        print(json.dumps({"account": safe_account}, indent=2))

        for symbol in config.mt5.symbols:
            bars = client.fetch_bars(
                symbol,
                config.mt5.timeframe,
                config.mt5.bars,
                config.mt5.max_bar_age_minutes,
            )
            print(
                json.dumps(
                    {
                        "symbol": symbol,
                        "timeframe": config.mt5.timeframe,
                        "closed_bars": len(bars),
                        "latest_closed_bar_utc": datetime.fromtimestamp(
                            bars[-1]["time"], timezone.utc
                        ).isoformat(),
                        "latest_close": bars[-1]["close"],
                        "latest_spread_points": bars[-1].get("spread"),
                    },
                    indent=2,
                )
            )


if __name__ == "__main__":
    main()
