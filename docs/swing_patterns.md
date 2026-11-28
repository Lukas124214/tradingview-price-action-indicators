# Swing Patterns

Source: [swing_patterns.pine](../indicators/swing_patterns.pine)

## What it shows

- A grey zigzag between swings, labelled HH / HL / LH / LL.
- **Double top / bottom**
- **Head & shoulders** and **inverse head & shoulders**
- **Ascending, descending and symmetrical triangles**
- A dashed **neckline** (breakout line), breakout labels, dotted price targets and a panel of setups being watched.

## How to read the signals

1. A pattern is drawn and named when it forms. This is only a setup.
2. It is confirmed when a candle **closes** through the neckline: ▲ breakout or ▼ breakdown.
3. The target is the pattern height projected from the neckline.
4. A setup is dropped if there is no breakout within "Wait for breakout max" bars. Double and head & shoulders patterns are also dropped if price closes beyond the pattern's extreme (the top or bottom, or the head). Triangles are watched in both directions.

The panel shows one bullish and one bearish setup with the price a close must cross.

## Key settings

| Setting | Default | Effect |
|---|---|---|
| Swing size (bars each side) | 5 | Bigger finds only major swings. |
| Equal-level tolerance (× ATR) | 0.5 | How close two levels must be to count as equal. |
| Minimum pattern depth (× ATR) | 1.0 | Ignores small patterns. |
| Wait for breakout max (bars) | 50 | How long a setup stays active. |
| Double / Head & shoulders / Triangles | on | Turn pattern types on or off. |
| Show zigzag / swing labels / panel | on | Display only. |
| Panel position | Bottom right | Any of the four corners. |
| Show breakout targets | on | Draws targets. **Also controls the breakout `alert()` messages.** |

## Known limitations

- **Patterns appear late**, because each swing needs "Swing size" bars to confirm. Drawings are placed back in time.
- Turning off **Show breakout targets** also stops breakout `alert()` messages. The "Bullish breakout" and "Bearish breakdown" conditions still work.
- Alerts contain no entry or stop loss price.
- Only one bullish and one bearish setup are tracked. A newer pattern replaces the older one.
- When several patterns match, the priority is head & shoulders, then double, then triangle.
- If the latest swing is extended to a higher high or lower low, patterns are not rechecked at that moment.
- Targets are not tracked: nothing tells you whether they were reached.
- Breakout labels can appear and disappear before the candle closes.
- Pattern detection is mechanical and will not always match what you would draw by hand.
