"""Dependency-free TOML configuration loader."""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import tomllib

@dataclass(frozen=True)
class MT5Config:
    terminal_path: str = ""
    expected_broker: str = "Exness"
    symbols: tuple[str, ...] = ("EURUSD", "GBPUSD", "USDJPY")
    timeframe: str = "M15"
    bars: int = 500
    max_bar_age_minutes: int = 45

@dataclass(frozen=True)
class AppConfig:
    mode: str = "demo"
    log_level: str = "INFO"
    mt5: MT5Config = MT5Config()
    trading_enabled: bool = False
    allow_live_account: bool = False

def load_config(path: str | Path) -> AppConfig:
    with Path(path).open("rb") as stream:
        raw = tomllib.load(stream)
    app, mt5, safety = raw.get("app", {}), raw.get("mt5", {}), raw.get("safety", {})
    config = AppConfig(
        mode=str(app.get("mode", "demo")).lower(),
        log_level=str(app.get("log_level", "INFO")).upper(),
        mt5=MT5Config(
            terminal_path=str(mt5.get("terminal_path", "")),
            expected_broker=str(mt5.get("expected_broker", "Exness")),
            symbols=tuple(str(x) for x in mt5.get("symbols", ["EURUSD"])),
            timeframe=str(mt5.get("timeframe", "M15")).upper(),
            bars=int(mt5.get("bars", 500)),
            max_bar_age_minutes=int(mt5.get("max_bar_age_minutes", 45)),
        ),
        trading_enabled=bool(safety.get("trading_enabled", False)),
        allow_live_account=bool(safety.get("allow_live_account", False)),
    )
    if config.mode != "demo":
        raise ValueError("Only demo mode is supported at this stage.")
    if config.trading_enabled or config.allow_live_account:
        raise ValueError("Trading and live-account access are disabled at this stage.")
    if not config.mt5.symbols or config.mt5.bars < 2 or config.mt5.max_bar_age_minutes <= 0:
        raise ValueError("Invalid symbols, bar count, or freshness threshold.")
    return config
