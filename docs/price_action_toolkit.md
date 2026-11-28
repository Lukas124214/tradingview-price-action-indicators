# Price Action Toolkit

Source: [price_action_toolkit.pine](../indicators/price_action_toolkit.pine)

## What it shows

- **Swing labels:** H/L for the first swings, then HH, LH, HL, LL.
- **Market structure:** BOS (break of structure) and CHoCH (change of character), marked when a candle closes beyond the last swing high or low. CHoCH is a break against the current structure direction.
- **Support / resistance:** dashed lines from the most recent swing highs and lows.
- **Candle patterns:** pin bar ("Pin"), engulfing ("Eng") and inside bar (orange square).
- **Fair value gaps:** shaded boxes where the current candle does not overlap the candle two bars back.
- **Trade signals:** BUY/SELL with entry, stop loss and TP1–TP3 lines.
- **Stats table** (bottom left by default).

## How to read the signals

- **BUY / SELL** is entered at the signal candle's close. Hover over the label to see entry, SL and targets.
- With the default source **Structure + Patterns**, a signal comes from a structure break, or from a pin bar or engulfing candle in the direction of the current structure.
- Only one trade is tracked at a time. New signals are ignored while it is open.
- The trade closes at the stop or at TP3. If one candle touches both the stop and a target, the stop is assumed to come first.
- **TP1/TP2/TP3** labels mark targets reached. **SL** is a stop out. **BE** is a breakeven exit after TP1.

Stats table: **Signals** is every signal, including one still open. **Reached TP1**, **Reached TP3**, **Stopped out** and **Breakeven exits** are shown as a share of that number. They can add up to more than 100%.

## Key settings

| Setting | Default | Effect |
|---|---|---|
| Swing strength | 5 | Bars needed on each side to confirm a swing. Higher gives fewer swings. |
| Max levels per side | 4 | Number of S/R lines kept. |
| Pin bar: wick ≥ X × body | 2.0 | Higher is stricter. The opposite wick must also be at most 25% of the range. |
| Only show patterns in EMA trend direction | off | Filters pin and engulfing patterns by the trend EMA (length 50). |
| Max open gaps per side / Remove gaps once filled | 10 / on | A gap counts as filled when price reaches its far edge. |
| Signal source | Structure + Patterns | Structure break, candle patterns, or both. |
| Stop loss method | Swing | Beyond the last swing (plus 0.2 × ATR), or 1.5 × ATR. Swing falls back to ATR if the swing is on the wrong side. |
| TP1 / TP2 / TP3 (× risk) | 1 / 2 / 3 | Targets as multiples of the distance to the stop. |
| Move stop to breakeven after TP1 | on | Moves the stop to entry once TP1 is reached. |
| Stats table position | Bottom left | Any of the four corners. |

## Known limitations

- **Swings appear late.** A swing is only confirmed after "Swing strength" more bars, and its label and line are then drawn back at the swing bar. History looks better than it did live.
- **Signals can change before the candle closes.** On a live candle, labels may appear and disappear. Wait for the close.
- The stats are a rough count, not a backtest: no fees, spread or slippage.
- With breakeven switched off, a trade stopped after TP1 is not counted under "Stopped out" or "Breakeven exits".
- The EMA filter does not apply to structure break signals or inside bars.
- Turning off "Pin bars" or "Engulfing" hides the markers, but those patterns can still trigger trade signals. Use **Signal source → Structure break** to exclude them.
- TradingView limits the number of drawings (500 each), so old ones disappear.
