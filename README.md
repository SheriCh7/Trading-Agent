# Trading-Agent

Local-first Forex research agent for Windows 10/11, designed for Intel Core i5, 16 GB RAM and CPU-only use.

## Current status
**Read-only MT5 demo data + first research strategy/backtester.** Reads closed OHLC bars from an already configured MetaTrader 5 DEMO terminal, generates deterministic EMA/RSI research signals, and can create a historical backtest report. No order placement, modification, or closing is implemented.

## Safety
- Only demo mode is accepted by configuration.
- The adapter verifies MT5 reports the connected account as DEMO.
- Broker metadata is checked against the configured broker (default: Exness).
- Trading and live-account flags must remain false; configuration validation rejects enabling them.
- Never commit account passwords, investor passwords, tokens, or local account configuration.
- No order-submission API is included. The backtest CLI only reads history and writes a local JSON report.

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

The read-only CLI prints a small account summary (account login is intentionally masked/omitted) and latest closed-candle details for each configured symbol. The currently forming candle is excluded. OHLC prices, timestamp ordering, tick volume, optional spread/real-volume fields, and candle freshness are validated before data is accepted. It stops if the terminal is disconnected, broker metadata does not match, the account is not DEMO, or data is stale.

## Limitations
- MT5 Python integration is Windows-specific; MT4 is not supported.
- No order execution, independent risk engine, demo order adapter, dashboard, or AI integration yet.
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


## Run a historical backtest from Exness MT5 (read-only)

The `forex-backtest` command connects only after verifying the account is DEMO, fetches closed historical bars for one configured symbol, reads the symbol's MT5 point size, and converts each bar's historical spread points into quote-price units. It then runs the EMA 20/50 + Wilder RSI 14 research baseline and saves a JSON report locally.

Reinstall the editable package after pulling/downloading updates so the new command entry point is registered:

```powershell
python -m pip install -e ".[mt5,dev]"
```

Example for the Exness suffix symbols:

```powershell
forex-backtest --config config.local.toml --symbol EURUSDm --bars 5000
```

The symbol must already be listed in `config.local.toml`. Repeat for `GBPUSDm` and `USDJPYm`. The default report path is `reports/backtest_SYMBOL_TIMEFRAME.json`; use `--output` to choose another path. The command requires at least 100 bars and will stop if the latest closed candle is stale, history is unavailable, the account is not DEMO, symbol point size is unknown, or historical spread fields are missing.

Optional assumptions can be supplied with `--slippage-price-per-side`, `--commission-per-unit-per-side`, and `--units`. Units are abstract research units, not MT5 lots. Historical spread is estimated from MT5 bar spread points; this is not tick-by-tick bid/ask execution. Swaps, financing, gaps, margin, partial fills, variable intrabar spread and broker-specific execution rules remain outside this prototype. Results are not a profitability forecast.

Run tests with:

```powershell
pytest -v
```

No orders are sent by this command.
