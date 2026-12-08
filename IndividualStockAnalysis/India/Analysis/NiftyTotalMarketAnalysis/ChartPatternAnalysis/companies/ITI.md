# ITI — ITI Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹284.93 is 8.3% above the last close ₹263.15.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half, no wedge.

![weekly chart with the general market](../charts/ITI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -14.7%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹263.15 | ₹331.75 | ₹210.76 | 20.7% | ₹246.04 | ₹269.64 | 3,101,100 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹296.25 | 2026-08-10 | ₹296.25 |
| cup low −29% ₹210.76 | 2026-10-26 | ₹210.76 |
| Pivot | 2026-11-23 | ₹284.93 |
| Last close | 2026-12-07 | ₹263.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.5% under the year's high ₹372.85 (2025-10-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 25.0% from ₹237.00 (2026-03-30) to ₹296.25 (2026-08-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 26.2%, 9.6%, 5.6%, 14.6%, 9.1%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 8.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.9% from the left peak ₹296.25 (2026-08-10) to the low ₹210.76 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.9% against the Nifty 500's 9.8% over the same weeks: 3.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 13 weekly closes (15.4%) in its lower third (≤ ₹239.26) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.9 months, 2026-08-10 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹253.15 on 2026-11-30, -2.3% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 131.0% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹253.15 against the base's midpoint ₹253.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹253.15 against the 10-week average ₹243.28 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.2% from the pivot ₹284.93 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹284.93 is 3.8% below the left peak ₹296.25 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-23 | Handle forming for 5 sessions; pivot ₹276.80 is 5.2% above the last close ₹263.15 | no | clear uptrend, depth, vs market, rounded, base length, shakeout, upper half |
| Base on top of base | 2026-11-03 | Second base forming for 24 sessions; pivot ₹284.93 is 8.3% above the last close ₹263.15 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Flat base | 2026-09-30 | Breakout on 2026-11-03 over the pivot ₹261.90 on volume +4911.9% vs normal; last close ₹263.15, +0.5% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth |
| Double bottom | 2026-04-22 | Breakout on 2026-06-18 over the pivot ₹310.80 on volume -49.6% vs normal; last close ₹263.15, -15.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Double bottom | 2025-12-19 | Breakout on 2026-04-22 over the pivot ₹297.70 on volume +439.8% vs normal; last close ₹263.15, -11.6% from the pivot | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
