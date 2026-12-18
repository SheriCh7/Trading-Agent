"""Broker-independent OHLCV validation helpers."""
from __future__ import annotations

from datetime import datetime, timezone
from math import isfinite
from typing import Any, Iterable, Mapping

REQUIRED_FIELDS = ("time", "open", "high", "low", "close", "tick_volume")


def validate_rates(rates: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Normalize MT5 bars and reject malformed or unsafe market data."""
    cleaned: list[dict[str, Any]] = []
    previous_time: int | None = None

    for index, item in enumerate(rates):
        missing = [field for field in REQUIRED_FIELDS if field not in item]
        if missing:
            raise ValueError(f"Bar {index} missing fields: {', '.join(missing)}")

        try:
            timestamp = int(item["time"])
            prices = {
                key: float(item[key]) for key in ("open", "high", "low", "close")
            }
            volume = int(item["tick_volume"])
        except (TypeError, ValueError, OverflowError) as exc:
            raise ValueError(f"Bar {index} contains non-numeric required data.") from exc

        if previous_time is not None and timestamp <= previous_time:
            raise ValueError("Bar timestamps must be strictly increasing and unique.")
        if not all(isfinite(value) and value > 0 for value in prices.values()):
            raise ValueError(f"Bar {index} contains invalid OHLC prices.")
        if prices["high"] < max(prices.values()) or prices["low"] > min(prices.values()):
            raise ValueError(f"Bar {index} high/low is inconsistent with OHLC values.")
        if volume < 0:
            raise ValueError(f"Bar {index} has negative tick volume.")

        bar: dict[str, Any] = {
            "time": timestamp,
            **prices,
            "tick_volume": volume,
        }

        for optional_volume in ("spread", "real_volume"):
            if optional_volume in item:
                try:
                    value = int(item[optional_volume])
                except (TypeError, ValueError, OverflowError) as exc:
                    raise ValueError(
                        f"Bar {index} has invalid {optional_volume}."
                    ) from exc
                if value < 0:
                    raise ValueError(f"Bar {index} has negative {optional_volume}.")
                bar[optional_volume] = value

        cleaned.append(bar)
        previous_time = timestamp

    if not cleaned:
        raise ValueError("MT5 returned no bars.")
    return cleaned


def check_freshness(
    last_bar_epoch: int,
    max_age_minutes: int,
    now: datetime | None = None,
) -> None:
    """Reject future-dated or stale bars using an aware UTC timestamp."""
    if max_age_minutes <= 0:
        raise ValueError("max_age_minutes must be positive.")

    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None:
        raise ValueError("now must be timezone-aware.")

    age_seconds = now.timestamp() - int(last_bar_epoch)
    if age_seconds < -60:
        raise ValueError("Last bar timestamp is unexpectedly in the future.")
    if age_seconds > max_age_minutes * 60:
        raise ValueError(f"Market data is stale ({age_seconds / 60:.1f} minutes old).")
