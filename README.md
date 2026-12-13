# maxlongartist

**Applied AI research · Browser security · Blockchain analytics**

I build tools for people working with live market data. My research focuses on how to tell when a result is misleading, whether the cause is overlap in an evaluation dataset or duplicate events in a blockchain feed.

## Selected software

**[Papertrade](https://github.com/maxlongartist/papertrade-extension) · JavaScript, Chrome Manifest V3**  
A browser extension for paired orders, conditional entries and wallet activity. A price trigger and a completed fill can happen at different times, so the interface makes queue state visible. The [privacy notes](https://github.com/maxlongartist/papertrade-extension/blob/main/PRIVACY.md) describe what stays in the browser and which services receive requests.

**[Vest Silo](https://github.com/maxlongartist/vest-silo) · Swift, WebKit**  
A compact macOS monitor for open positions, unrealized P&L and drawdown across accounts. It uses a separate WebKit session and can sit along a screen edge while the trading window is out of view.

## Three questions you can test

| Question | What the example shows |
| --- | --- |
| [Can a retrieval model recognize the incident instead of learning the category?](https://github.com/maxlongartist/maxlongartist/blob/main/NOTES.md#retrieval) | Accuracy falls from 100% to 80% when related reports are held out together. |
| [What changed in an extension update?](https://github.com/maxlongartist/maxlongartist/blob/main/NOTES.md#permissions) | A permission moves from optional to required even though its name stays the same. |
| [How much token volume survived a chain reorganization?](https://github.com/maxlongartist/maxlongartist/blob/main/NOTES.md#transfers) | A raw sum of 32 units becomes 14 after selecting one branch and removing duplicates. |

These are small synthetic examples. [Read the methods and run the tests](https://github.com/maxlongartist/maxlongartist/blob/main/NOTES.md) with Python 3.10 or newer. No accounts, API keys or third-party packages needed.
