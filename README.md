# Applied AI · Browser security · Blockchain analytics

I build tools that check what software claims happened. A coding agent can pass a test by weakening it. A browser can accept a click and lose the form value. A transaction can succeed while the intended operation remains unconfirmed.

I work in **Python, TypeScript, JavaScript and Swift**. My public projects include runnable experiments, regression tests and standalone components from larger applications.

## Selected work

| Project | What I built and tested |
| --- | --- |
| [Agent evaluation harness](https://github.com/maxlongartist/agent-eval-harness) | Compared Python assertions before and after an agent edit. [Three examples](https://github.com/maxlongartist/agent-eval-harness/blob/main/cases.json) show why a successful exit code alone can miss a regression. |
| [Local inference benchmark](https://github.com/maxlongartist/local-inference-bench) | Measured two memory configurations on an RTX 4060 Laptop GPU. Median short-request decode speed fell from **70.95 to 68.00 tokens/s** with the lower host-memory profile. [22 recorded requests](https://github.com/maxlongartist/local-inference-bench/blob/main/measurements.csv). |
| [DreamHuntr](https://github.com/maxlongartist/dreamhuntr-reliability) | Built browser-agent safeguards for sensitive forms. [33 tests](https://github.com/maxlongartist/dreamhuntr-reliability/tree/main/tests/lib) cover origin checks, private file writes, field verification and human review. |
| [Ethereum receipt checks](https://github.com/maxlongartist/ethereum-receipt-checks) | Checked chain identity, block membership and finality against RPC responses. [Failure cases](https://github.com/maxlongartist/ethereum-receipt-checks/blob/main/tests/test_chain.py) show where the evidence stops short of proving settlement. |
| [Market Signal Lab](https://github.com/maxlongartist/market-signal-lab) | Built extensions for Vest and Lighter and a [Hyperliquid wallet screener](https://github.com/maxlongartist/market-signal-lab/tree/main/trader-confluence) that checks for offsetting exposure. |
| [THEOMACHY](https://github.com/maxlongartist/theomachy-sim) | Built a deterministic TypeScript simulation. [Replay checks](https://github.com/maxlongartist/theomachy-sim/blob/main/test/transcript.ts) test whether recorded inputs can reproduce a claimed result. |

## More engineering work

- **Local inference** · [EmberRun](https://github.com/maxlongartist/EmberRun) runs SmolLM2-135M on the CPU in C11 with a configurable resident weight budget and a local chat API. [Local Inference Bench](https://github.com/maxlongartist/local-inference-bench) records per-request timings and memory profiles.
- **Browser privacy** · [Veilclip](https://github.com/maxlongartist/veilclip) is a Chrome extension that reviews and redacts sensitive text before copying, with no host permissions or background worker.
- **Networking and macOS** · [Gateway Scout](https://github.com/maxlongartist/gateway-scout) ranks VPN gateways when measurements are stale or missing. [Vest Silo](https://github.com/maxlongartist/vest-silo) monitors account positions in a native desktop widget.
- **DeFi and market simulation** · [Liquidity Lab](https://github.com/maxlongartist/liquidity-lab) compares concentrated liquidity models. [Market Replay Lab](https://github.com/maxlongartist/market-replay-lab) tests quote timing and incomplete valuations.
- **Risk and execution** · [Vanguard](https://github.com/maxlongartist/vanguard-risk-engine) accounts for pending orders. [Lighter Strategy Lab](https://github.com/maxlongartist/lighter-strategy-lab), [Trading Desks](https://github.com/maxlongartist/trading-desks) and [Papertrade](https://github.com/maxlongartist/papertrade-extension) cover market structure and browser tools.

[Research notes and small experiments](https://github.com/maxlongartist/maxlongartist/blob/main/NOTES.md) · Retrieval leakage, extension permissions and blockchain reorganizations
