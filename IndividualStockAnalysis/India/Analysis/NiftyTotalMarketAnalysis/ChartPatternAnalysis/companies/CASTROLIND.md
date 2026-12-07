# CASTROLIND — Castrol India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-09-18 over the pivot ₹195.00 on volume +316.0% vs normal; last close ₹191.38, -1.9% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/CASTROLIND.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹191.38 | ₹203.40 | ₹170.10 | 5.9% | ₹191.78 | ₹189.04 | 3,220,072 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-12-24 | ₹202.40 | |
| Cup low | 2026-03-24 | ₹170.10 | 16.0% below the peak |
| Handle starts (the pivot) | 2026-08-06 | ₹195.00 | 3.7% below the left peak |
| Handle low | 2026-08-31 | ₹184.10 | 5.6% below the pivot |
| Breakout | 2026-09-18 | ₹197.14 | volume 10,045,320 |
| Last close | 2026-12-07 | ₹191.38 | -1.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.7% under the year's high ₹251.95 (2025-03-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.5% from ₹162.60 (2025-01-28) to ₹202.40 (2025-12-24) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.2%); ranges 4.0%, 2.6%, 1.7%, 3.6%, 2.5%, 5.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 50.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19, 2026-08-07, 2026-09-18); 1 such down week(s) (2026-08-14) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.0% from the left peak ₹202.40 (2025-12-24) to the low ₹170.10 (2026-03-24) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.0% against the Nifty 500's 14.3% over the same weeks: 1.1x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 20 weekly closes (15.0%) in its lower third (≤ ₹180.87) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 8.8 months, 2025-12-24 to 2026-09-18 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 30 sessions (6.0 weeks) from 2026-08-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹184.10 on 2026-08-31, 3.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 73.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹184.10 against the base's midpoint ₹186.25 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹184.10 against the 10-week average ₹185.91 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.6% from the pivot ₹195.00 (a big cup: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹195.00 is 3.7% below the left peak ₹202.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +316.0% against the 50-day average on 2026-09-18 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹197.14, +1.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-17 | 14.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk |
| 2026-02-19 | 10.5% | Breakout on 2026-05-04 over the pivot ₹185.76 on volume +27.3% vs normal; last close ₹191.38, +3.0% from the pivot | no | clear uptrend, prior uptrend, depth, rounded, base length, shakeout, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
