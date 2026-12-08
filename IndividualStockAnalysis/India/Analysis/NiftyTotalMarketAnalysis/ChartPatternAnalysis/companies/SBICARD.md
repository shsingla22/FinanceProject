# SBICARD — SBI Cards and Payment Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹600.90 is 6.8% above the last close ₹562.55.** Does not qualify — fails clear uptrend, prior uptrend, vs market, upper half, above 10wk.

![weekly chart with the general market](../charts/SBICARD.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -35.8%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹562.55 | ₹906.40 | ₹519.05 | 37.9% | ₹562.31 | ₹605.29 | 1,129,560 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹675.00 | 2026-09-08 | ₹675.00 |
| cup low −23% ₹519.05 | 2026-10-28 | ₹519.05 |
| Pivot | 2026-11-12 | ₹600.90 |
| Last close | 2026-12-07 | ₹562.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.1% under the year's high ₹965.00 (2025-10-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.4% from ₹565.45 (2026-06-11) to ₹675.00 (2026-09-08) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 4.6%, 3.9%, 5.9%, 7.1%, 1.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 61.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.1% from the left peak ₹675.00 (2026-09-08) to the low ₹519.05 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.1% against the Nifty 500's 7.3% over the same weeks: 3.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 10 weekly closes (50.0%) in its lower third (≤ ₹571.03) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.0 months, 2026-09-08 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹545.45 on 2026-12-04, 4.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹545.45 against the base's midpoint ₹597.02 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹545.45 against the 10-week average ₹562.38 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.2% from the pivot ₹600.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹600.90 is 11.0% below the left peak ₹675.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-02-19 | Right side of the W forming for 196 sessions; pivot ₹675.00 is 20.0% above the last close ₹562.55 | no | clear uptrend, prior uptrend, vs market, base length, middle |
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹600.90 is 6.8% above the last close ₹562.55 | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
