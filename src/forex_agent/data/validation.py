"""Broker-independent OHLCV validation helpers."""
from __future__ import annotations
from datetime import datetime, timezone
from math import isfinite
from typing import Iterable, Mapping, Any

REQUIRED_FIELDS = ("time", "open", "high", "low", "close", "tick_volume")

def validate_rates(rates: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    cleaned: list[dict[str, Any]] = []
    previous_time: int | None = None
    for index, item in enumerate(rates):
        missing = [field for field in REQUIRED_FIELDS if field not in item]
        if missing:
            raise ValueError(f"Bar {index} missing fields: {', '.join(missing)}")
        timestamp = int(item["time"])
        if previous_time is not None and timestamp <= previous_time:
            raise ValueError("Bar timestamps must be strictly increasing and unique.")
        prices = {key: float(item[key]) for key in ("open", "high", "low", "close")}
        if not all(isfinite(value) and value > 0 for value in prices.values()):
            raise ValueError(f"Bar {index} contains invalid OHLC prices.")
        if prices["high"] < max(prices.values()) or prices["low"] > min(prices.values()):
            raise ValueError(f"Bar {index} high/low is inconsistent with OHLC values.")
        volume = int(item["tick_volume"])
        if volume < 0:
            raise ValueError(f"Bar {index} has negative tick volume.")
        bar = {"time": timestamp, **prices, "tick_volume": volume}
        if "spread" in item:
            bar["spread"] = int(item["spread"])
        if "real_volume" in item:
            bar["real_volume"] = int(item["real_volume"])
        cleaned.append(bar)
        previous_time = timestamp
    if not cleaned:
        raise ValueError("MT5 returned no bars.")
    return cleaned

def check_freshness(last_bar_epoch: int, max_age_minutes: int, now: datetime | None = None) -> None:
    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None:
        raise ValueError("now must be timezone-aware.")
    age_seconds = now.timestamp() - int(last_bar_epoch)
    if age_seconds < -60:
        raise ValueError("Last bar timestamp is unexpectedly in the future.")
    if age_seconds > max_age_minutes * 60:
        raise ValueError(f"Market data is stale ({age_seconds / 60:.1f} minutes old).")
