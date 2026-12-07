# DCBBANK — DCB Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-02-10 over the pivot ₹198.00 on volume +56.4% vs normal; last close ₹219.11, +10.7% from the pivot.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half.

![weekly chart](../charts/DCBBANK.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹219.11 | ₹242.99 | ₹157.95 | 9.8% | ₹213.43 | ₹200.92 | 1,639,323 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-01-29 | ₹203.70 | |
| Cup low | 2026-02-01 | ₹175.34 | 13.9% below the peak |
| Handle starts (the pivot) | 2026-02-03 | ₹198.00 | 2.8% below the left peak |
| Handle low | 2026-02-06 | ₹188.44 | 4.8% below the pivot |
| Breakout | 2026-02-10 | ₹198.58 | volume 4,174,812 |
| Last close | 2026-12-07 | ₹219.11 | +10.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 100.9% from ₹101.41 (2025-03-03) to ₹203.70 (2026-01-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 9.8%, 9.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-06) traded 42.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-02-01) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.9% from the left peak ₹203.70 (2026-01-29) to the low ₹175.34 (2026-02-01) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.9% against the Nifty 500's 2.3% over the same weeks: 6.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 2 weekly closes (50.0%) in its lower third (≤ ₹184.79) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.4 months, 2026-01-29 to 2026-02-10 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-02-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹188.44 on 2026-02-06, -0.2% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 36.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹188.44 against the base's midpoint ₹189.52 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹188.44 against the 10-week average ₹178.47 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 4.8% from the pivot ₹198.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹198.00 is 2.8% below the left peak ₹203.70 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +56.4% against the 50-day average on 2026-02-10 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹198.58, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-02 | 13.0% | Breakout on 2026-01-14 over the pivot ₹186.28 on volume +52.9% vs normal; last close ₹219.11, +17.6% from the pivot | no | vs market, base length, upper half, above 10wk |
| 2026-04-27 | 17.9% | Cup without a handle: the right side ran past the left peak ₹205.90 on 2026-08-26 without a pullback of a week | no | vs market |
| 2026-07-27 | 12.1% | Cup without a handle: the right side ran past the left peak ₹204.74 on 2026-08-26 without a pullback of a week | no | vs market, rounded, base length |
| 2026-09-08 | 18.3% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-11-25 | 16.7% | Right side at the high — handle not yet formed | no | vs market, rounded, base length, handle length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
