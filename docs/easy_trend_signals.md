# Easy Trend Signals

Source: [easy_trend_signals.pine](../indicators/easy_trend_signals.pine)

## What it shows

Three checks:

1. **Trend line** (Supertrend): is price trending up or down?
2. **Big trend** (200 EMA): is price above or below it?
3. **Momentum** (RSI 14): above or below 50?

It draws the green/red trend line, the grey 200 EMA, coloured candles, trade labels and an info panel.

| Candle colour | Meaning |
|---|---|
| Bright green | 3 of 3 checks up |
| Pale green | 2 of 3 up |
| Pale red | 2 of 3 down |
| Bright red | 3 of 3 down |

## How to read the signals

- **BUY / SELL** appears when the enabled checks first line up, no trade is open, and price is on the correct side of the trend line. Hover over the label for the prices.
- **TP1 ✓ / TP2 ✓** mark targets reached. The trade ends at TP2.
- **EXIT** means a candle closed on the other side of the trend line before TP2.
- The trend line acts as a trailing stop. The panel shows its current value. TP1 and TP2 are calculated from its value at entry.

## Key settings

| Setting | Default | Effect |
|---|---|---|
| Sensitivity | 3.0 | Supertrend factor. Higher gives fewer signals. |
| Trend line ATR length | 10 | ATR period for the trend line. |
| Only trade with the big trend | on | Requires the EMA check. |
| Big trend EMA length | 200 | EMA period. |
| Require momentum | on | Requires the RSI check. |
| Take profit 1 / 2 (× risk) | 1.5 / 3.0 | Targets as multiples of the entry-to-stop distance. |
| Colour candles / Show info panel | on | Display only. |
| Panel position | Top right | Any of the four corners. |

## Known limitations

- Trend-following tools give many false signals in sideways markets.
- **Signals can change before the candle closes.** Wait for the close.
- The exit is on a candle **close** beyond the trend line, so the loss can be larger than the distance shown at entry. This is not a hard stop order.
- If one candle reaches TP2 and also flips the trend, it is recorded as TP2.
- TP1 does not move the stop or close part of the trade.
- TP and EXIT events do not send `alert()` messages. Use the "Trend line flipped" condition to be told to check open trades.
- The 200 EMA needs plenty of history to be meaningful.
- The panel says "Big trend (200)" even if you change the EMA length.
