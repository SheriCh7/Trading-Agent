# Free Local Forex AI Agent — Build Plan

## 1. Goal
Build a free, local-first Forex research, backtesting and demo-trading agent for Windows 10/11. The machine has 16 GB RAM, an Intel Core i5 CPU and no dedicated GPU. Start with demo trading only. Live trading remains disabled until a separate readiness review and explicit manual approval.

## 2. Non-negotiable principles
- No paid API, paid LLM, paid data subscription or VPS is required by this design.
- Local LLM is optional and advisory: it may summarize research and explain signals, but must never submit or approve orders.
- Deterministic Python strategy logic generates candidate signals.
- An independent deterministic risk engine must approve every order.
- Reject stale, incomplete, malformed or suspicious market data.
- Never promise profitability. Backtest results do not guarantee future results.
- Broker spreads, commissions, swaps, slippage, internet and hardware can still create costs.
- Respect data-provider licences, redistribution restrictions, website terms and rate limits.

## 3. Hardware-aware baseline
| Component | Initial choice |
|---|---|
| OS | Windows 10/11 64-bit |
| CPU | Intel Core i5, CPU-only |
| RAM | 16 GB |
| GPU | No dedicated GPU required |
| Python | Start with Python 3.11 in an isolated venv; pin versions after compatibility tests |
| Local LLM | Ollama with a small quantized 1.5B-class model, optional |
| LLM context | Start around 2K tokens |
| LLM threads | Limit to 2–4 CPU threads; benchmark before increasing |
| Data store | SQLite + Parquet/CSV |
| UI | Optional local Streamlit dashboard |
| Execution | MetaTrader 5 terminal + Python integration, demo account only |

Keep the LLM unloaded during large backtests if memory pressure occurs. Run one backtest at a time. Start with five major pairs and M15/H1/H4. Begin with a smaller historical sample, validate data, then expand. SSD is strongly preferred.

## 4. Suggested software layers
1. **Market data:** MT5 demo feed and permitted historical data; normalize timestamps to UTC; retain bid/ask where available.
2. **Data quality:** missing bars, duplicates, gaps, timezone, outlier and stale-feed checks.
3. **Indicators:** deterministic Python implementations; version every calculation.
4. **Strategy:** explicit entry, exit, invalidation and no-trade rules. SMC concepts must use only information available at decision time.
5. **Backtest:** chronological data; bid/ask spread, commission, swap, slippage, latency assumptions and realistic order rules.
6. **Risk engine:** sizing, max risk, daily loss, drawdown, exposure/correlation, margin and spread gates; kill switch.
7. **Execution adapter:** demo-only MT5 integration, idempotent order requests, retries, reconciliation and audit logs.
8. **Agent layer:** analyst/research/risk/audit roles; read-only tools by default.
9. **Dashboard:** local-only monitoring and reports.

## 5. Risk-engine minimum gates
- Fixed maximum risk per trade, configurable and conservative.
- Maximum daily loss and total drawdown.
- Maximum simultaneous positions and correlated exposure.
- Maximum spread and minimum free margin.
- Stop-loss required unless a documented strategy exception is approved.
- Reject if stop distance, lot size, symbol contract size or tick value cannot be verified.
- Reject duplicate/stale signals and duplicate order requests.
- Kill switch on data outage, repeated execution errors, unexpected position mismatch or risk-limit breach.
- Every decision records input snapshot, rule version, outcome and reason.

## 6. Development phases
### Phase 0 — Machine and environment inventory
Confirm exact i5 generation, cores/threads, SSD/HDD and available disk. Create isolated Python environment and pin dependencies.

### Phase 1 — Data-only demo connection
Connect to MT5 demo, read account/symbol metadata and candles. No order placement. Validate UTC timestamps, bid/ask and missing data.

### Phase 2 — Strategy baseline
Implement a simple, explainable baseline (for example trend filter + pullback) before adding SMC. Write unit tests and signal contracts.

### Phase 3 — Historical backtesting
Use chronological splits, realistic spread/fees/swaps/slippage and out-of-sample testing. Include walk-forward analysis and avoid look-ahead bias.

### Phase 4 — Independent risk engine
Test position sizing and every rejection gate. Risk engine must be callable independently of the LLM.

### Phase 5 — Demo execution
Enable order placement only on a demo account after tests. Add idempotency, retry handling, broker response checks, position reconciliation and a kill switch.

### Phase 6 — Local agent skills
Add specialist research and review roles. Give agents read-only data and report tools; do not expose unrestricted shell, credentials or order-placement tools.

### Phase 7 — Demo observation
Run a sustained demo period, review every trade and compare live demo fills with backtest assumptions. Any live-mode proposal requires a separate manual review; it is not part of this initial build.

## 7. Acceptance checklist
- [ ] All dependencies install in a clean Windows environment.
- [ ] Data timestamps and bid/ask validated.
- [ ] Unit tests cover indicators, signals, sizing and risk gates.
- [ ] Backtest has no look-ahead leakage.
- [ ] Fees, spread, swaps and slippage included.
- [ ] Every order passes independent risk checks.
- [ ] Demo-only mode enforced in configuration and execution code.
- [ ] Kill switch and reconciliation tested.
- [ ] Logs contain no passwords, tokens or account secrets.
- [ ] Agent cannot bypass deterministic risk controls.

## 8. Not in scope yet
Unattended live trading, paid data, cloud LLMs, GPU purchase, high-frequency trading, martingale/grid recovery systems and claims of guaranteed returns.
