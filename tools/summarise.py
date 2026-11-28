"""Write summaries/YYYY-MM-DD.md for each completed US session. Never overwrites one.

Data: Yahoo Finance chart endpoint (unofficial, public). Nothing is estimated.
"""
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

OUT = Path(__file__).resolve().parent.parent / "summaries"
FIRST = dt.date(2026, 11, 27)  # first session published
NY, MNL = ZoneInfo("America/New_York"), ZoneInfo("Asia/Manila")
INDICES = [("S&P 500", "%5EGSPC"), ("Nasdaq Composite", "%5EIXIC"), ("Dow Jones Industrial Average", "%5EDJI")]
SWING = 0.35  # per cent reversal that ends one move in the timeline


def fetch(symbol, interval, span):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?interval={interval}&range={span}"
    raw = subprocess.run(["curl", "-sf", "-m", "30", "-A", "Mozilla/5.0", url],
                         capture_output=True, text=True, check=True).stdout
    result = json.loads(raw)["chart"]["result"][0]
    quote = result["indicators"]["quote"][0]
    rows = []
    for i, stamp in enumerate(result["timestamp"]):
        row = {k: quote[k][i] for k in ("open", "high", "low", "close")}
        if None not in row.values():
            row["t"] = dt.datetime.fromtimestamp(stamp, NY)
            rows.append(row)
    return rows


def pct(a, b):
    return (b - a) / a * 100


def when(t):
    m = t.astimezone(MNL)
    nxt = " (+1 day)" if m.date() > t.date() else ""
    return f"{t:%H:%M} | {m:%H:%M}{nxt}"


def swings(points):
    """Zigzag over (time, price): turning points separated by at least SWING per cent."""
    turns, lo, hi, up, ext = [points[0]], points[0], points[0], None, points[0]
    for p in points[1:]:
        if up is None:
            lo, hi = min(lo, p, key=lambda x: x[1]), max(hi, p, key=lambda x: x[1])
            if pct(lo[1], p[1]) >= SWING:
                up, ext = True, p
                if lo != turns[-1]:
                    turns.append(lo)
            elif -pct(hi[1], p[1]) >= SWING:
                up, ext = False, p
                if hi != turns[-1]:
                    turns.append(hi)
        elif (p[1] > ext[1]) == up and p[1] != ext[1]:
            ext = p
        elif abs(pct(ext[1], p[1])) >= SWING:
            turns.append(ext)
            up, ext = not up, p
    if ext != turns[-1]:
        turns.append(ext)
    if points[-1] != turns[-1]:
        turns.append(points[-1])
    return turns


def note(day, data, retrieved):
    daily, intraday = data["S&P 500"]
    bars = [b for b in intraday if b["t"].date() == day]
    final = bars[-1]["t"]  # the closing print, 16:00 or 13:00 on early-close days
    five = bars
    close_time = final + dt.timedelta(minutes=5)
    if (final.hour, final.minute) in ((13, 0), (16, 0)):  # closing print: fold into the last bar
        five, close_time = bars[:-1], final
        five[-1] = dict(five[-1], close=bars[-1]["close"],
                        high=max(five[-1]["high"], bars[-1]["high"]), low=min(five[-1]["low"], bars[-1]["low"]))

    table, day_row = [], None
    for name, _ in INDICES:
        rows = data[name][0]
        idx = next((i for i, r in enumerate(rows) if r["t"].date() == day), None)
        if idx is None or idx == 0:
            table.append(f"| {name} | data unavailable | | | | |")
            continue
        r, prev = rows[idx], rows[idx - 1]["close"]
        table.append(f"| {name} | {r['open']:,.2f} | {r['high']:,.2f} | {r['low']:,.2f} | {r['close']:,.2f} | {pct(prev, r['close']):+.2f}% |")
        if name == "S&P 500":
            day_row = (r, prev)

    # Timeline: five-minute closes, timed at the end of each bar.
    points = [(five[0]["t"], five[0]["open"])]
    points += [(min(b["t"] + dt.timedelta(minutes=5), close_time), b["close"]) for b in five]
    turns = swings(points)
    moves = [f"| {when(a[0])} | {when(b[0])} | {'Rose' if b[1] > a[1] else 'Fell'} | {pct(a[1], b[1]):+.2f}% | {a[1]:,.2f} → {b[1]:,.2f} |"
             for a, b in zip(turns, turns[1:])]

    blocks, start = [], five[0]["t"]
    while start < close_time:
        end = min(start + dt.timedelta(minutes=30), close_time)
        chunk = [b for b in five if start <= b["t"] < end]
        if chunk:
            o, c = chunk[0]["open"], chunk[-1]["close"]
            word = "Up" if c > o else "Down" if c < o else "Flat"
            blocks.append(f"| {when(start)} | {when(end)} | {word} | {pct(o, c):+.2f}% |")
        start = end

    high = max(five, key=lambda b: b["high"])
    low = min(five, key=lambda b: b["low"])
    summary = "The official daily figures were unavailable."
    if day_row:
        r, prev = day_row
        summary = (f"The S&P 500 {'rose' if r['close'] > prev else 'fell'} {abs(pct(prev, r['close'])):.2f}% from the previous close, "
                   f"to {r['close']:,.2f}. It opened {pct(prev, r['open']):+.2f}% from that close and moved "
                   f"{pct(r['open'], r['close']):+.2f}% from open to close, within a range of {pct(r['low'], r['high']):.2f}%.")
    early = " This was a shortened session." if close_time.hour < 16 else ""

    return "\n".join([
        f"# US Market {day}", "",
        f"**Session:** {day:%A}, {day.day} {day:%B %Y}, {five[0]['t']:%H:%M} to {close_time:%H:%M} New York time.{early}", "",
        summary, "",
        "## Daily figures", "| Index | Open | High | Low | Close | Change |", "|---|---|---|---|---|---|", *table, "",
        "## S&P 500: principal moves",
        f"A move ends when price reverses by at least {SWING}% on five-minute closes. The session high and low below use prices within each bar, so their times may differ slightly.", "",
        "| From (NY) | From (Manila) | To (NY) | To (Manila) | Direction | Change | Level |", "|---|---|---|---|---|---|---|", *moves, "",
        f"- **Session high:** {high['high']:,.2f}, in the five minutes from {high['t']:%H:%M} New York.",
        f"- **Session low:** {low['low']:,.2f}, in the five minutes from {low['t']:%H:%M} New York.", "",
        "## S&P 500: half hour by half hour",
        "| From (NY) | From (Manila) | To (NY) | To (Manila) | Direction | Change |", "|---|---|---|---|---|---|", *blocks, "",
        "## Source and limits",
        f"- Yahoo Finance chart data (unofficial public endpoint) for ^GSPC, ^IXIC and ^DJI, retrieved {retrieved:%Y-%m-%d %H:%M} Manila time.",
        "- Figures are as supplied and have not been checked against a second source.",
        "- This records what occurred. It does not explain causes and is not advice.", ""])


def main():
    now = dt.datetime.now(NY)
    data = {name: (fetch(sym, "1d", "1mo"), fetch(sym, "5m", "1mo") if name == "S&P 500" else []) for name, sym in INDICES}
    days = sorted({b["t"].date() for b in data["S&P 500"][1]})
    # Today's session counts only after 16:15 New York.
    days = [d for d in days if d >= FIRST and (d < now.date() or now.time() >= dt.time(16, 15))]
    written = []
    for day in days:
        path = OUT / f"{day}.md"
        if path.exists():
            continue
        text = note(day, data, now.astimezone(MNL))
        if "--dry-run" in sys.argv:
            print(text)
            continue
        OUT.mkdir(exist_ok=True)
        with path.open("x", encoding="utf-8") as f:
            f.write(text)
        written.append(path.name)
    if "--dry-run" not in sys.argv:
        print("Written: " + ", ".join(written) if written else "Nothing new: no completed session without a note.")


if __name__ == "__main__":
    main()
