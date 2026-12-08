# IRCON — IRCON International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹118.99 is 11.3% above the last close ₹106.93.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/IRCON.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -32.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹106.93 | ₹186.44 | ₹95.76 | 42.6% | ₹105.95 | ₹119.64 | 5,235,648 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹122.96 | 2026-09-30 | ₹122.96 |
| cup low −22% ₹95.76 | 2026-10-26 | ₹95.76 |
| Pivot | 2026-11-11 | ₹118.99 |
| Last close | 2026-12-07 | ₹106.93 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 34.0% under the year's high ₹186.44 (2025-12-26) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.0% from ₹101.60 (2026-09-29) to ₹122.96 (2026-09-30) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 12.5%, 10.2%, 6.1%, 5.1%, 4.8%, 1.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 28.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.1% from the left peak ₹122.96 (2026-09-30) to the low ₹95.76 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.1% against the Nifty 500's 3.8% over the same weeks: 5.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 6 weekly closes (50.0%) in its lower third (≤ ₹104.83) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.2 months, 2026-09-30 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹104.85 on 2026-11-19, 5.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 31.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹104.85 against the base's midpoint ₹109.36 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹104.85 against the 10-week average ₹106.06 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.9% from the pivot ₹118.99 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹118.99 is 3.2% below the left peak ₹122.96 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-11 | Handle forming for 7 sessions; pivot ₹112.47 is 5.2% above the last close ₹106.93 | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half |
| Double bottom | 2026-11-11 | Right side of the W forming for 18 sessions; pivot ₹112.47 is 5.2% above the last close ₹106.93 | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom |
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹118.99 is 11.3% above the last close ₹106.93 | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
