# Trading-Agent

Local-first Forex research agent for Windows 10/11, designed for Intel Core i5, 16 GB RAM and CPU-only use.

## Current status
**Foundation + read-only MT5 demo data adapter (initial implementation).** Reads account metadata and closed OHLC bars from an already configured MetaTrader 5 terminal. No order placement, modification, or closing is implemented. Strategy, backtesting and independent risk engine remain future work.

## Safety
- Only demo mode is accepted by configuration.
- The adapter verifies MT5 reports the connected account as DEMO.
- Broker metadata is checked against the configured broker (default: Exness).
- Trading and live-account flags must remain false; configuration validation rejects enabling them.
- Never commit account passwords, investor passwords, tokens, or local account configuration.
- No order-submission API is included in this stage.

## Requirements
- Windows 10/11, Python 3.11+
- MetaTrader 5 desktop terminal installed and signed in to an Exness DEMO account
- MT5 terminal running; requested symbols available in Market Watch

## PowerShell setup
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[mt5,dev]"
Copy-Item config.example.toml config.local.toml
```

Edit config.local.toml to use exact symbol spellings shown in Exness Market Watch. Some account types may show suffixes. Do not put credentials in this file.

## Tests
```powershell
pytest
```

## Read-only demo data check
Open Exness MT5, sign in to the DEMO account, and keep the terminal running:
```powershell
forex-agent --config config.local.toml
```

The CLI prints a small account summary (account login is intentionally masked/omitted) and latest closed-candle details for each configured symbol. The currently forming candle is excluded. OHLC prices, timestamp ordering, tick volume, optional spread/real-volume fields, and candle freshness are validated before data is accepted. It stops if the terminal is disconnected, broker metadata does not match, the account is not DEMO, or data is stale.

## Limitations
- MT5 Python integration is Windows-specific; MT4 is not supported.
- No order execution, strategy signals, backtesting, dashboard, or AI integration yet.
- Symbol names and data availability depend on the Exness account/server.
- OHLC bars are not tick-level execution data and cannot establish profitability.
- Candle freshness thresholds need to reflect timeframe and market session.

See BUILD_PLAN.md, PUBLIC_REPO_AUDIT.md, and skills/ for the roadmap and workflow specifications.

## Local skill workflows
The safe skill loader discovers the Forex workflow Markdown files and their local Markdown references. It does not run ZIP-supplied Python scripts or make network calls.

```powershell
python -m pip install -e ".[dev]"
forex-skills list
forex-skills suggest "audit stale OHLC candles"
forex-skills show forex-market-data
pytest -q
```
See [Skill Engine](docs/SKILL_ENGINE.md) and [ZIP Porting Gate](docs/ZIP_PORTING_GATE.md).


## Strategy research and backtesting (no order execution)

The first deterministic research baseline is EMA 20/50 crossover with Wilder RSI 14 confirmation. A bullish crossover is considered only when RSI is in the configured 50–70 band; a bearish crossover uses 30–50. Signals are generated from closed bars only.

The backtester acts on a signal at the **next bar open**, closes on an opposite confirmed signal, and closes any remaining position at the final close. It accepts explicit cost assumptions in quote-price units:

- `spread_price`: full bid/ask spread in price units (not broker points)
- `slippage_price_per_side`: assumed adverse slippage per side
- `commission_per_unit_per_side`: commission assumption per unit, per side
- `units`: fixed research position size

Example (after installing the project in the active environment):

```python
from forex_agent.backtest import run_backtest
from forex_agent.data.validation import validate_rates

# bars should be chronological, validated, closed OHLC bars from an allowed source.
bars = validate_rates(your_historical_rates)
report = run_backtest(
    bars,
    spread_price=0.00006,  # example only; use symbol/session-specific assumptions
    slippage_price_per_side=0.00001,
    commission_per_unit_per_side=0.0,
    units=1.0,
)
print(report["summary"])
```

The backtester is a research estimate, not a broker execution simulator. It does not yet model swaps, financing, gaps, margin, partial fills, variable spread, contract sizing, or broker-specific execution rules. Do not compare results across symbols without using appropriate symbol-specific cost assumptions. No order placement is implemented.
