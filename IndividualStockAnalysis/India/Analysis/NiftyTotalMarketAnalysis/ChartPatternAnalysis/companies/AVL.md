# AVL — Aditya Vision Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-06-15 over the pivot ₹562.40 on volume +107.4% vs normal; last close ₹539.85, -4.0% from the pivot.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/AVL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹539.85 | ₹705.00 | ₹436.55 | 23.4% | ₹549.04 | ₹585.95 | 166,736 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-05-11 | ₹570.85 | |
| Cup low | 2026-06-02 | ₹500.75 | 12.3% below the peak |
| Handle starts (the pivot) | 2026-06-05 | ₹562.40 | 1.5% below the left peak |
| Handle low | 2026-06-11 | ₹516.10 | 8.2% below the pivot |
| Breakout | 2026-06-15 | ₹567.40 | volume 523,574 |
| Last close | 2026-12-07 | ₹539.85 | -4.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.7% under the year's high ₹598.70 (2025-11-04); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 74.3% from ₹327.60 (2025-06-19) to ₹570.85 (2026-05-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 11.2%, 7.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-05) traded 80.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.3% from the left peak ₹570.85 (2026-05-11) to the low ₹500.75 (2026-06-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.3% against the Nifty 500's 2.3% over the same weeks: 5.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 0 of the cup's 4 weekly closes (0.0%) in its lower third (≤ ₹524.12) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-05-11 to 2026-06-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-06-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹516.10 on 2026-06-11, 2.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 31.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹516.10 against the base's midpoint ₹535.80 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹516.10 against the 10-week average ₹527.72 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 8.2% from the pivot ₹562.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹562.40 is 1.5% below the left peak ₹570.85 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +107.4% against the 50-day average on 2026-06-15 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹567.40, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-12 | 18.4% | Breakout on 2026-04-13 over the pivot ₹493.00 on volume +41.4% vs normal; last close ₹539.85, +9.5% from the pivot | no | clear uptrend, base length, upper half, above 10wk, no wedge |
| 2026-06-25 | 12.1% | Base failed — the handle broke the cup's low | no | vs market, base length, handle length, upper half |
| 2026-09-18 | 12.6% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
