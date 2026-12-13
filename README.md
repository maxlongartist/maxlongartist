# maxlongartist

**Applied AI research · Browser security · Blockchain analytics**

I study how local AI models perform, how browser agents handle sensitive data and what blockchain records can tell us about a transaction.

## Featured research and engineering

| Project | Question | Evidence |
| --- | --- | --- |
| [Local inference benchmark](https://github.com/maxlongartist/local-inference-bench) | What happens to throughput when a model uses less host memory? | [22 recorded requests](https://github.com/maxlongartist/local-inference-bench/blob/main/measurements.csv) on an RTX 4060 Laptop GPU. Median short-request decode rates were 70.95 and 68.00 tokens/s across two configurations. |
| [DreamHuntr](https://github.com/maxlongartist/dreamhuntr-reliability) | How can a browser agent protect applicant data and preserve human control? | [Origin checks and private file writes](https://github.com/maxlongartist/dreamhuntr-reliability#local-application-security), form verification and 33 regression tests. |
| [Ethereum receipt checks](https://github.com/maxlongartist/ethereum-receipt-checks) | What does a successful transaction receipt actually prove? | [Simulated RPC responses](https://github.com/maxlongartist/ethereum-receipt-checks/blob/main/tests/test_chain.py) test block membership and finality checks while keeping application settlement separate. |

## Market analytics and software

- [Market Signal Lab](https://github.com/maxlongartist/market-signal-lab) screens Hyperliquid wallets for offsetting exposure and shares signal logic across Vest, Lighter and Robinhood Chain.
- [Lighter Strategy Lab](https://github.com/maxlongartist/lighter-strategy-lab) models multi-timeframe market structure. [Vanguard](https://github.com/maxlongartist/vanguard-risk-engine) checks risk limits for pending orders and filled positions.
- [Trading Desks](https://github.com/maxlongartist/trading-desks) and [Papertrade](https://github.com/maxlongartist/papertrade-extension) bring account and order controls into the browser. [Vest Silo](https://github.com/maxlongartist/vest-silo) monitors positions and drawdown on macOS.

## Three questions you can test

| Question | What the example shows |
| --- | --- |
| [Can a retrieval model recognize the incident instead of learning the category?](https://github.com/maxlongartist/maxlongartist/blob/main/NOTES.md#retrieval) | Accuracy falls from 100% to 80% when related reports are held out together. |
| [What changed in an extension update?](https://github.com/maxlongartist/maxlongartist/blob/main/NOTES.md#permissions) | A permission moves from optional to required even though its name stays the same. |
| [How much token volume survived a chain reorganization?](https://github.com/maxlongartist/maxlongartist/blob/main/NOTES.md#transfers) | A raw sum of 32 units becomes 14 after selecting one branch and removing duplicates. |

These are small synthetic examples. [Read the methods and run the tests](https://github.com/maxlongartist/maxlongartist/blob/main/NOTES.md) with Python 3.10 or newer. No accounts, API keys or third-party packages needed.
