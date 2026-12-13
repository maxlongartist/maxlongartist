# maxlongartist

**Applied AI research · Browser security · Blockchain analytics**

I build browser agents and market analysis tools. I’m interested in how software checks its own work. Did a form actually retain an answer? Does a wallet appear profitable because part of its exposure is hidden? Can a pending order use up a portfolio slot before it fills?

## Selected projects

| Project | What to explore |
| --- | --- |
| [DreamHuntr](https://github.com/maxlongartist/dreamhuntr-reliability) · JavaScript | How an agent reads forms back, identifies ambiguous submit buttons and leaves consent to the applicant. |
| [Market Signal Lab](https://github.com/maxlongartist/market-signal-lab) · JavaScript | Shared signal logic for Vest, Lighter and Robinhood Chain, plus [Hyperliquid wallet screening](https://github.com/maxlongartist/market-signal-lab/tree/main/trader-confluence) for offsetting positions. |
| [Vanguard](https://github.com/maxlongartist/vanguard-risk-engine) · Python | A risk engine that counts pending orders alongside filled positions. [Regression tests](https://github.com/maxlongartist/vanguard-risk-engine/blob/main/test_risk.py) reproduce the edge cases. |
| [Trading Desks](https://github.com/maxlongartist/trading-desks) · Manifest V3 | Vest Eval Desk and Lighter Stop Desk extensions, plus Vest Guard’s drawdown and payout calculations. |
| [Papertrade](https://github.com/maxlongartist/papertrade-extension) · JavaScript | Paired orders, conditional entries and queue visibility. [Privacy notes](https://github.com/maxlongartist/papertrade-extension/blob/main/PRIVACY.md) document which data leaves the browser. |
| [Vest Silo](https://github.com/maxlongartist/vest-silo) · Swift, WebKit | A macOS widget that tracks positions, unrealized P&L and drawdown across accounts. |

## Three questions you can test

| Question | What the example shows |
| --- | --- |
| [Can a retrieval model recognize the incident instead of learning the category?](https://github.com/maxlongartist/maxlongartist/blob/main/NOTES.md#retrieval) | Accuracy falls from 100% to 80% when related reports are held out together. |
| [What changed in an extension update?](https://github.com/maxlongartist/maxlongartist/blob/main/NOTES.md#permissions) | A permission moves from optional to required even though its name stays the same. |
| [How much token volume survived a chain reorganization?](https://github.com/maxlongartist/maxlongartist/blob/main/NOTES.md#transfers) | A raw sum of 32 units becomes 14 after selecting one branch and removing duplicates. |

These are small synthetic examples. [Read the methods and run the tests](https://github.com/maxlongartist/maxlongartist/blob/main/NOTES.md) with Python 3.10 or newer. No accounts, API keys or third-party packages needed.
