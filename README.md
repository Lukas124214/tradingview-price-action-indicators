# TradingView Price Action Indicators

Three Pine Script v5 indicators for reading price action on TradingView: a full price action toolkit, a simplified trend-following signal tool for beginners, and a classic chart pattern detector. All three draw directly on the price chart and can send alerts. They are indicators, not strategies: they do not place orders and have not been backtested as trading systems.

**Copy the code from the website:** https://lukas124214.github.io/tradingview-price-action-indicators/

**US market summaries:** https://lukas124214.github.io/tradingview-price-action-indicators/summaries.html (a record of what happened each session, not advice)

| Indicator | What it does | Guide |
|---|---|---|
| [Price Action Toolkit](indicators/price_action_toolkit.pine) | Swings, BOS/CHoCH, S/R levels, candlestick patterns, fair value gaps, and BUY/SELL signals with SL and TP1–TP3 | [Guide](docs/price_action_toolkit.md) |
| [Easy Trend Signals](indicators/easy_trend_signals.pine) | Beginner-friendly BUY/SELL when Supertrend, 200 EMA and RSI agree, with TP1/TP2 | [Guide](docs/easy_trend_signals.md) |
| [Swing Patterns](indicators/swing_patterns.pine) | Double tops/bottoms, head & shoulders and triangles, with breakout confirmation and targets | [Guide](docs/swing_patterns.md) |

## How to install in TradingView

1. Open a chart on TradingView and open the **Pine Editor** panel.
2. Select all the code in the editor and **delete it**, including the template TradingView adds for you. If you skip this, you get error **CE10243** ("two declaration statements").
3. Copy the whole contents of one `.pine` file from [indicators/](indicators/) and paste it in.
4. Click **Save**.
5. Click **Add to chart**.

Repeat with a new, empty script for each indicator.

## How to set alerts

1. Add the indicator to your chart.
2. Open the **Create alert** dialog.
3. Set **Condition** to the indicator.
4. Choose **Any alert() function call**.
5. Create the alert.

What the message contains depends on the indicator:

| Indicator | `alert()` message |
|---|---|
| Price Action Toolkit | BUY/SELL, ticker, entry, SL, TP1, TP2, TP3 |
| Easy Trend Signals | BUY/SELL, ticker, entry, stop (trend line), TP1, TP2 |
| Swing Patterns | Pattern forming, or breakout with a price target. **No entry or SL.** |

The `alert()` calls fire on bar close. Each indicator also offers named conditions (for example "BUY signal") in the same list. Those send a fixed text without prices; if you use one, set its frequency to once per bar close.

An alert keeps the settings it was created with. After changing inputs or updating the code, delete the alert and create it again.

## Disclaimer

These are **educational tools, not financial advice**. Signals, stop losses and targets are mechanical calculations that can be wrong, and past behaviour does not predict future results. Test with TradingView's **Bar Replay** and **Paper Trading** before even considering real money. You are responsible for your own trading decisions. The software is provided without warranty (see [LICENSE](LICENSE)).

## Changelog

### Unreleased

- Added a US market summaries page to the website, updated automatically each weekday.

### v1.1.0

- Added a panel position setting to all three indicators. Defaults differ so panels no longer overlap: Price Action Toolkit bottom left, Easy Trend Signals top right, Swing Patterns bottom right.
- Redesigned the website: a home page and a page with all three scripts and Copy code buttons.

### v1.0.0

- Initial release: Price Action Toolkit, Easy Trend Signals and Swing Patterns.

## License

[MIT](LICENSE)
