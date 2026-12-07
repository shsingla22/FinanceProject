# BALKRISIND — Balkrishna Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹2,458.40 is 5.9% above the last close ₹2,321.60.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, shakeout.

![weekly chart](../charts/BALKRISIND.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,321.60 | ₹2,775.00 | ₹1,964.70 | 16.3% | ₹2,230.61 | ₹2,229.40 | 203,449 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-05 | ₹2,558.00 | |
| Cup low | 2026-10-13 | ₹1,964.70 | 23.2% below the peak |
| Handle starts (the pivot) | 2026-12-01 | ₹2,458.40 | 3.9% below the left peak |
| Handle low | 2026-12-03 | ₹2,285.50 | 7.0% below the pivot |
| Last close | 2026-12-07 | ₹2,321.60 | -5.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.8% under the year's high ₹2,775.00 (2026-02-10); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 29.8% from ₹1,970.00 (2026-06-11) to ₹2,558.00 (2026-08-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 15.2%, 5.9%, 4.6%, 3.0%, 7.3%, 1.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 40.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.2% from the left peak ₹2,558.00 (2026-08-05) to the low ₹1,964.70 (2026-10-13) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.2% against the Nifty 500's 9.0% over the same weeks: 2.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 14 weekly closes (35.7%) in its lower third (≤ ₹2,162.47) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-05 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,285.50 on 2026-12-03, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 61.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,285.50 against the base's midpoint ₹2,261.35 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,285.50 against the 10-week average ₹2,202.56 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.0% from the pivot ₹2,458.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,458.40 is 3.9% below the left peak ₹2,558.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-10 | 29.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, base length, handle length, upper half, above 10wk, handle drop |
| 2026-04-17 | 12.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-05-29 | 16.2% | Breakout on 2026-07-30 over the pivot ₹2,287.00 on volume +1965.8% vs normal; last close ₹2,321.60, +1.5% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-06-25 | 13.3% | Cup without a handle: the right side ran past the left peak ₹2,287.00 on 2026-07-31 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
