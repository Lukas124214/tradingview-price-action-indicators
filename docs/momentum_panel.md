# Momentum Panel

Source: [momentum_panel.pine](../indicators/momentum_panel.pine)

## What it shows

RSI **or** MACD in a separate pane (choose with **Show**), plus a readout.

## How to read it

- RSI above 50: recent gains have outweighed recent losses.
- MACD line above its signal line: momentum has recently improved.

## Key settings

| Setting | Default | Effect |
|---|---|---|
| Show | RSI | RSI or MACD. |
| RSI length / levels | 14 / 70 and 30 | |
| MACD lengths | 12 / 26 / 9 | |
| Readout position | Top right | Any corner. |

## Known limitations

- An RSI can stay high or low for a long time in a strong trend.
- Values change until the candle closes.
- All four alert conditions are available whichever view is shown.
