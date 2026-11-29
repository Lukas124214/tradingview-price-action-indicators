# Position Size Calculator

Source: [position_size_calculator.pine](../indicators/position_size_calculator.pine)

## What it shows

Entry, stop and target lines, and a panel with direction, amount at risk, size, position value and reward to risk.

## How to read it

Enter your own figures. Size = amount at risk ÷ ((distance to stop + costs) × point value). Direction is long when entry is above the stop.

## Key settings

| Setting | Default | Effect |
|---|---|---|
| Account size | 0 | In the symbol's currency. |
| Risk per trade % | 0 | No figure is suggested. |
| Entry / Stop / Target | 0 | Target is optional. |
| Fees + slippage per unit | 0 | In price points. |

## Known limitations

- **No currency conversion.** The account figure must be in the symbol's currency.
- It does not round to your broker's lot or minimum size, or check margin or leverage.
- A gap or poor fill can lose more than the amount shown.
- It places no orders.
