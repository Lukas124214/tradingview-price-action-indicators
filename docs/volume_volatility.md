# Volume & Volatility

Source: [volume_volatility.pine](../indicators/volume_volatility.pine)

## What it shows

Volume columns with their average (spikes in yellow), relative volume, ATR and ATR as a percentage of price.

## How to read it

- Relative volume of 2.00× means twice the average of the previous bars.
- ATR describes how far price has typically moved per bar, not the direction.

## Key settings

| Setting | Default | Effect |
|---|---|---|
| Volume average length | 20 | Bars before the current one. |
| Volume spike at | 2.0× | Yellow column and alert. |
| ATR length | 14 | |
| Readout position | Top right | Any corner. |

## Known limitations

- Needs volume data. Volume on forex and CFDs is usually tick or broker volume.
- The current bar's volume is incomplete until it closes.
