from pathlib import Path
import pytest
from forex_agent.config import load_config

def write_config(tmp_path: Path, safety: str = 'trading_enabled = false\nallow_live_account = false') -> Path:
    path = tmp_path / "settings.toml"
    path.write_text(
        '[app]\nmode = "demo"\n'
        '[mt5]\nexpected_broker = "Exness"\nsymbols = ["EURUSD"]\n'
        'timeframe = "M15"\nbars = 100\nmax_bar_age_minutes = 45\n'
        '[safety]\n' + safety + '\n',
        encoding="utf-8",
    )
    return path

def test_loads_demo_config(tmp_path):
    config = load_config(write_config(tmp_path))
    assert config.mode == "demo"
    assert config.mt5.expected_broker == "Exness"
    assert config.trading_enabled is False

def test_rejects_live_mode(tmp_path):
    path = write_config(tmp_path).read_text(encoding="utf-8").replace('mode = "demo"', 'mode = "live"')
    target = tmp_path / "live.toml"
    target.write_text(path, encoding="utf-8")
    with pytest.raises(ValueError, match="demo mode"):
        load_config(target)

def test_rejects_order_execution_flag(tmp_path):
    with pytest.raises(ValueError, match="disabled"):
        load_config(write_config(tmp_path, "trading_enabled = true\nallow_live_account = false"))

def test_rejects_live_account_flag(tmp_path):
    with pytest.raises(ValueError, match="disabled"):
        load_config(write_config(tmp_path, "trading_enabled = false\nallow_live_account = true"))
