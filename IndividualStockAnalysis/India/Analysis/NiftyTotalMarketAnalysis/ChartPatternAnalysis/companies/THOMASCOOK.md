# THOMASCOOK — Thomas Cook (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹155.00 is 17.3% above the last close ₹132.19.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, handle drop.

![weekly chart](../charts/THOMASCOOK.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹132.19 | ₹155.00 | ₹85.25 | 14.7% | ₹109.10 | ₹105.82 | 4,961,546 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-01-01 | ₹150.50 | |
| Cup low | 2026-10-30 | ₹85.25 | 43.4% below the peak |
| Handle starts (the pivot) | 2026-11-25 | ₹155.00 | -3.0% below the left peak |
| Handle low | 2026-11-30 | ₹123.00 | 20.6% below the pivot |
| Last close | 2026-12-07 | ₹132.19 | -14.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.7% under the year's high ₹202.55 (2024-12-27) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.3% from ₹118.25 (2025-02-18) to ₹150.50 (2026-01-01) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.7%; the stock's usual weekly range 9.4%); ranges 30.6%, 12.6%, 3.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 13.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-20, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 43.4% from the left peak ₹150.50 (2026-01-01) to the low ₹85.25 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 43.4% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 43.4% against the Nifty 500's 14.8% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 29 of the cup's 48 weekly closes (60.4%) in its lower third (≤ ₹107.00) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 11.2 months, 2026-01-01 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹123.00 on 2026-11-30, 3.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 214.6% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹123.00 against the base's midpoint ₹117.88 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹123.00 against the 10-week average ₹105.11 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 20.6% from the pivot ₹155.00 (a big cup: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹155.00 is -3.0% ABOVE the left peak ₹150.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-04-17 | 21.3% | Cup without a handle: the right side ran past the left peak ₹111.75 on 2026-06-10 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, base length |
| 2026-06-18 | 17.0% | Breakout on 2026-08-21 over the pivot ₹111.45 on volume +1615.5% vs normal; last close ₹132.19, +18.6% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, handle drop |
| 2026-08-24 | 13.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-11-25 | 20.6% | Right side at the high — handle not yet formed | no | vs market, rounded, base length, handle length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
