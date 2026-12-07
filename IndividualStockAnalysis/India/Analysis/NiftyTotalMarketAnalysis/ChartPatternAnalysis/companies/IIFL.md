# IIFL — IIFL Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-08-10 over the pivot ₹623.00 on volume -45.5% vs normal; last close ₹540.75, -13.2% from the pivot — since fallen below the handle's low.** Does not qualify — fails vs market, base length, shakeout, breakout volume.

![weekly chart](../charts/IIFL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹540.75 | ₹705.00 | ₹409.10 | 23.3% | ₹583.56 | ₹575.69 | 5,683,057 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-01-06 | ₹675.00 | |
| Cup low | 2026-04-27 | ₹409.10 | 39.4% below the peak |
| Handle starts (the pivot) | 2026-07-31 | ₹623.00 | 7.7% below the left peak |
| Handle low | 2026-08-03 | ₹602.40 | 3.3% below the pivot |
| Breakout | 2026-08-10 | ₹625.90 | volume 1,368,223 |
| Last close | 2026-12-07 | ₹540.75 | -13.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 141.2% from ₹279.80 (2025-03-04) to ₹675.00 (2026-01-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 10.6%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 29.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-30, 2026-05-15); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 39.4% from the left peak ₹675.00 (2026-01-06) to the low ₹409.10 (2026-04-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 39.4% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 39.4% against the Nifty 500's 14.5% over the same weeks: 2.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 16 of the cup's 30 weekly closes (53.3%) in its lower third (≤ ₹497.73) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 7.1 months, 2026-01-06 to 2026-08-10 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-07-31 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹602.40 on 2026-08-03, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 60.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹602.40 against the base's midpoint ₹542.05 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹602.40 against the 10-week average ₹548.86 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 3.3% from the pivot ₹623.00 (a big cup: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹623.00 is 7.7% below the left peak ₹675.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -45.5% against the 50-day average on 2026-08-10 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹625.90, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-08-24 | 12.8% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-11-11 | 22.5% | Cup forming — right side not yet recovered: 22.1% below the left peak, 22.5% deep so far | no | vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
