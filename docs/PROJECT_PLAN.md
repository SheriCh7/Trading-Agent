# Free Local Forex AI Agent — Project Plan

Target: Intel Core i5, 16 GB RAM, CPU-only, Windows 10/11. Start with demo trading only.

## Zero-paid-service policy
No paid LLM APIs, paid data subscriptions, paid VPS or mandatory hosted services. Local tools and free public sources only. Broker spreads, commissions, swaps and connectivity costs may still apply.

## Architecture
- Market data: read-only MT5 adapter and historical Dukascopy import.
- Data quality: UTC normalization, missing bars, duplicate bars, stale ticks and spread checks.
- Features: Pandas, NumPy, ATR, EMA, RSI and confirmed SMC structures.
- Strategies: independent, versioned Python modules.
- Risk gate: position sizing, exposure limits, daily loss limit, spread cap and kill switch.
- Backtesting: chronological event simulation with bid/ask, spread, commission, swap and slippage.
- Local AI: Ollama + small quantized model, called on demand; no broker permissions.
- Storage/UI: SQLite, Parquet and local Streamlit dashboard.

## Phases
1. Environment and repository setup; confirm i5 generation, Windows build, disk type.
2. Read-only MT5 market data and historical data ingestion.
3. Data validation and feature indicators.
4. Baseline EMA trend/pullback and breakout strategies.
5. SMC features with point-in-time confirmation and no look-ahead.
6. Independent risk engine and realistic backtesting.
7. Demo-only MT5 execution with reconciliation and kill switch.
8. Forward demo validation; live mode remains disabled pending separate review.

## Hardware settings
Start with a 1B–2B quantized local model; 2,048-token context; inference on demand; one backtest at a time; five major FX pairs; M15/H1/H4. Keep at least 4–5 GB RAM free for Windows and terminal overhead.

## Hard rules
No LLM direct order access; no martingale/grid recovery; fail closed on stale data or missing contract specs; keep secrets out of Git; no live mode by default.
