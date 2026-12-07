# SBIN — State Bank of India

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-07-20 over the pivot ₹1,059.80 on volume +6.9% vs normal; last close ₹1,129.80, +6.6% from the pivot.** Does not qualify — fails vs market, upper half, breakout volume.

![weekly chart](../charts/SBIN.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,129.80 | ₹1,234.70 | ₹933.90 | 8.5% | ₹1,048.38 | ₹1,028.06 | 13,794,480 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-04-20 | ₹1,120.95 | |
| Cup low | 2026-05-18 | ₹933.90 | 16.7% below the peak |
| Handle starts (the pivot) | 2026-07-02 | ₹1,059.80 | 5.5% below the left peak |
| Handle low | 2026-07-14 | ₹1,011.40 | 4.6% below the pivot |
| Breakout | 2026-07-20 | ₹1,060.00 | volume 17,089,767 |
| Last close | 2026-12-07 | ₹1,129.80 | +6.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.2% under the year's high ₹1,234.70 (2026-02-24); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 51.3% from ₹741.00 (2025-04-09) to ₹1,120.95 (2026-04-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 1.9%; the stock's usual weekly range 3.1%); ranges 3.7%, 3.3%, 3.3%, 3.7%, 3.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-29) traded 76.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.7% from the left peak ₹1,120.95 (2026-04-20) to the low ₹933.90 (2026-05-18) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.7% against the Nifty 500's 3.9% over the same weeks: 4.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 9 weekly closes (44.4%) in its lower third (≤ ₹996.25) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.0 months, 2026-04-20 to 2026-07-20 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-07-02 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,011.40 on 2026-07-14, 2.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 59.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,011.40 against the base's midpoint ₹1,027.42 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,011.40 against the 10-week average ₹1,004.35 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 4.6% from the pivot ₹1,059.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,059.80 is 5.5% below the left peak ₹1,120.95 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +6.9% against the 50-day average on 2026-07-20 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹1,060.00, +0.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-24 | 21.0% | Base failed — the handle broke the cup's low | no | base length, upper half, above 10wk, handle drop |
| 2026-08-07 | 16.6% | Cup without a handle: the right side ran past the left peak ₹1,124.50 on 2026-11-19 without a pullback of a week | no | — |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
