# IRCTC — Indian Railway Catering And Tourism Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹486.40 is 9.1% above the last close ₹445.65.** Does not qualify — fails clear uptrend, prior uptrend, upper half, above 10wk.

![weekly chart with the general market](../charts/IRCTC.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -34.9%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹445.65 | ₹712.55 | ₹435.00 | 37.5% | ₹452.27 | ₹482.24 | 1,065,058 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹527.00 | 2026-08-10 | ₹527.00 |
| cup low −17% ₹435.00 | 2026-10-30 | ₹435.00 |
| Pivot | 2026-11-11 | ₹486.40 |
| Last close | 2026-12-07 | ₹445.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.1% under the year's high ₹743.00 (2025-08-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 8.6% from ₹485.30 (2026-07-28) to ₹527.00 (2026-08-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 2.4%; the stock's usual weekly range 4.0%); ranges 6.6%, 3.6%, 5.4%, 6.1%, 1.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 67.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-13) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.5% from the left peak ₹527.00 (2026-08-10) to the low ₹435.00 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.5% against the Nifty 500's 9.8% over the same weeks: 1.8x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 8 of the cup's 14 weekly closes (57.1%) in its lower third (≤ ₹465.67) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.9 months, 2026-08-10 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹438.50 on 2026-12-04, 3.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 81.3% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹438.50 against the base's midpoint ₹481.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹438.50 against the 10-week average ₹453.12 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.8% from the pivot ₹486.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹486.40 is 7.7% below the left peak ₹527.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-10 | Right side of the W forming for 82 sessions; pivot ₹465.95 is 4.6% above the last close ₹445.65 | no | clear uptrend, prior uptrend, second bottom, upper half, above 10wk |
| Flat base | 2026-09-18 | Flat base forming for 54 sessions; pivot ₹486.40 is 9.1% above the last close ₹445.65 | no | clear uptrend, prior uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
