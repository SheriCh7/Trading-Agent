"""Read-only connection to an already configured MetaTrader 5 terminal."""
from __future__ import annotations
from datetime import datetime, timezone
import logging
from typing import Any
from .validation import check_freshness, validate_rates

LOG = logging.getLogger(__name__)
TIMEFRAME_NAMES = ("M1", "M5", "M15", "M30", "H1", "H4", "D1", "W1", "MN1")

class MT5ReadOnlyClient:
    """Read terminal/account/market data only. No order methods are exposed."""
    def __init__(self, terminal_path: str = "", expected_broker: str = "Exness") -> None:
        self.terminal_path, self.expected_broker, self.mt5 = terminal_path, expected_broker, None

    def connect(self) -> dict[str, Any]:
        try:
            import MetaTrader5 as mt5
        except ImportError as exc:
            raise RuntimeError("MetaTrader5 package missing. Run: pip install -e '.[mt5]'") from exc
        self.mt5 = mt5
        initialized = mt5.initialize(path=self.terminal_path) if self.terminal_path else mt5.initialize()
        if not initialized:
            error = mt5.last_error()
            self.mt5 = None
            raise RuntimeError(f"MT5 initialize failed: {error}")
        terminal, account = mt5.terminal_info(), mt5.account_info()
        if terminal is None or account is None:
            error = mt5.last_error()
            self.close()
            raise RuntimeError(f"Could not read MT5 terminal/account info: {error}")
        server, company = str(getattr(account, "server", "")), str(getattr(terminal, "company", ""))
        if self.expected_broker and self.expected_broker.lower() not in f"{server} {company}".lower():
            self.close()
            raise RuntimeError(f"Broker mismatch. Expected {self.expected_broker}; detected {server!r}/{company!r}.")
        if getattr(account, "trade_mode", None) != getattr(mt5, "ACCOUNT_TRADE_MODE_DEMO", 0):
            self.close()
            raise RuntimeError("Safety stop: MT5 account is not identified as DEMO.")
        result = {"login": int(getattr(account, "login", 0)), "server": server,
                  "company": company, "currency": str(getattr(account, "currency", "")),
                  "balance": float(getattr(account, "balance", 0.0)),
                  "equity": float(getattr(account, "equity", 0.0)), "trade_mode": "DEMO"}
        LOG.info("Connected to verified demo account on %s", server)
        return result

    def fetch_bars(self, symbol: str, timeframe: str = "M15", count: int = 500,
                   max_age_minutes: int = 45) -> list[dict[str, Any]]:
        if self.mt5 is None:
            raise RuntimeError("MT5 is not connected.")
        if timeframe not in TIMEFRAME_NAMES or count < 2:
            raise ValueError("Unsupported timeframe or bar count.")
        mt5 = self.mt5
        tf = getattr(mt5, "TIMEFRAME_" + timeframe, None)
        if tf is None:
            raise RuntimeError("Installed MT5 package lacks timeframe constant " + timeframe)
        if not mt5.symbol_select(symbol, True):
            raise RuntimeError(f"Could not select {symbol}: {mt5.last_error()}")
        raw = mt5.copy_rates_from_pos(symbol, tf, 0, count)
        if raw is None:
            raise RuntimeError(f"MT5 returned no rates for {symbol}: {mt5.last_error()}")
        records = [dict(zip(raw.dtype.names, row)) for row in raw]
        bars = validate_rates(records)
        if len(bars) < 2:
            raise RuntimeError("At least two rates are required to exclude the forming candle.")
        closed = bars[:-1]  # exclude the currently forming candle
        check_freshness(closed[-1]["time"], max_age_minutes, datetime.now(timezone.utc))
        LOG.info("Fetched %d closed %s bars for %s", len(closed), timeframe, symbol)
        return closed

    def close(self) -> None:
        if self.mt5 is not None:
            self.mt5.shutdown()
            self.mt5 = None

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()
