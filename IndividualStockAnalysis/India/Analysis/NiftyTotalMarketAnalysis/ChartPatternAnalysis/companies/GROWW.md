# GROWW — Billionbrains Garage Ventures Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-04-09 over the pivot ₹184.50 on volume +106.3% vs normal; last close ₹236.34, +28.1% from the pivot.** Does not qualify — fails vs market, handle length, upper half, above 10wk, handle drop.

![weekly chart](../charts/GROWW.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹236.34 | ₹242.88 | ₹142.11 | 2.7% | ₹213.35 | ₹201.50 | 40,584,972 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-11-18 | ₹193.80 | |
| Cup low | 2025-12-10 | ₹142.11 | 26.7% below the peak |
| Handle starts (the pivot) | 2026-01-30 | ₹184.50 | 4.8% below the left peak |
| Handle low | 2026-03-09 | ₹146.00 | 20.9% below the pivot |
| Breakout | 2026-04-09 | ₹186.66 | volume 65,612,880 |
| Last close | 2026-12-07 | ₹236.34 | +28.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 4 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 4 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-02) traded 26.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-10); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.7% from the left peak ₹193.80 (2025-11-18) to the low ₹142.11 (2025-12-10) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.7% against the Nifty 500's 2.4% over the same weeks: 11.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 6 weekly closes (66.7%) in its lower third (≤ ₹159.34) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.7 months, 2025-11-18 to 2026-04-09 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 46 sessions (9.2 weeks) from 2026-01-30 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹146.00 on 2026-03-09, 4.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 22.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹146.00 against the base's midpoint ₹167.96 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹146.00 against the 10-week average ₹164.48 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 20.9% from the pivot ₹184.50 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹184.50 is 4.8% below the left peak ₹193.80 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +106.3% against the 50-day average on 2026-04-09 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹186.66, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-30 | 17.3% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-04-29 | 20.8% | Base failed — the handle broke the cup's low | no | vs market, rounded, handle length, upper half, above 10wk, handle drop |
| 2026-07-16 | 14.9% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk |
| 2026-08-25 | 13.3% | Base failed — the handle broke the cup's low | no | rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
