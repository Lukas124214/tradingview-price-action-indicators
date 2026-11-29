# Trend & Levels

Source: [trend_levels.pine](../indicators/trend_levels.pine)

## What it shows

- EMA 20, 50 and 200.
- Session VWAP (intraday charts with volume).
- Optional Bollinger Bands.
- The previous day's high, low and close (intraday charts).

## How to read it

- Price relative to the 200 EMA describes the longer direction.
- VWAP is the volume-weighted average price of the current session.
- Previous day levels are reference areas, not guaranteed turning points.

## Key settings

| Setting | Default | Effect |
|---|---|---|
| Fast / Middle / Slow EMA | 20 / 50 / 200 | Average lengths. |
| Show session VWAP | on | Intraday only. |
| Show Bollinger Bands | off | 20 periods, 2 standard deviations. |
| Show previous day levels | on | Intraday only. |

## Known limitations

- Moving averages lag price and give many false crosses in sideways markets.
- VWAP needs volume data; some indices have none.
- Alerts use named conditions, not `alert()` calls.
