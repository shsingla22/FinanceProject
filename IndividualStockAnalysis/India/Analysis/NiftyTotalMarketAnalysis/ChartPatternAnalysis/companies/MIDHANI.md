# MIDHANI — Mishra Dhatu Nigam Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹428.00 is 10.1% above the last close ₹388.80.** Does not qualify — fails vs market, base length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/MIDHANI.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +20.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹388.80 | ₹482.40 | ₹266.65 | 19.4% | ₹391.65 | ₹410.90 | 957,175 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹465.85 | 2026-10-06 | ₹465.85 |
| cup low −23% ₹356.40 | 2026-10-26 | ₹356.40 |
| Pivot | 2026-11-12 | ₹428.00 |
| Last close | 2026-12-07 | ₹388.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.4% under the year's high ₹482.40 (2026-09-08); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 74.7% from ₹266.65 (2026-03-30) to ₹465.85 (2026-10-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.8%; the stock's usual weekly range 8.1%); ranges 12.1%, 6.2%, 7.0%, 7.8%, 2.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 49.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.5% from the left peak ₹465.85 (2026-10-06) to the low ₹356.40 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.5% against the Nifty 500's 3.8% over the same weeks: 6.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 6 weekly closes (50.0%) in its lower third (≤ ₹392.88) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-10-06 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹364.60 on 2026-11-26, 7.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 29.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹364.60 against the base's midpoint ₹411.12 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹364.60 against the 10-week average ₹396.87 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 14.8% from the pivot ₹428.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹428.00 is 8.1% below the left peak ₹465.85 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-08 | Right side of the W forming for 61 sessions; pivot ₹428.00 is 10.1% above the last close ₹388.80 | no | vs market, second bottom |
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹428.00 is 10.1% above the last close ₹388.80 | no | clear uptrend, flat length |
| Double bottom | 2026-06-10 | Breakout on 2026-09-08 over the pivot ₹456.60 on volume +3434.6% vs normal; last close ₹388.80, -14.8% from the pivot — since fallen below the base's last low | no | depth, vs market, shakeout, upper half, above 10wk |
| Double bottom | 2026-08-13 | Breakout on 2026-09-08 over the pivot ₹439.00 on volume +3434.6% vs normal; last close ₹388.80, -11.4% from the pivot | no | depth, vs market, base length |
| Base on top of base | 2026-06-09 | Breakout on 2026-09-08 over the pivot ₹456.60 on volume +3434.6% vs normal; last close ₹388.80, -14.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows |
| Flat base | 2026-05-08 | Breakout on 2026-06-09 over the pivot ₹449.90 on volume +136.6% vs normal; last close ₹388.80, -13.6% from the pivot | no | clear uptrend, flat length, flat depth |
| Ascending base | 2026-03-17 | Breakout on 2026-06-04 over the pivot ₹438.70 on volume +498.6% vs normal; last close ₹388.80, -11.4% from the pivot | no | clear uptrend, higher lows, market pullbacks |
| Cup with handle | 2026-01-29 | Breakout on 2026-02-10 over the pivot ₹372.30 on volume -58.7% vs normal; last close ₹388.80, +4.4% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, breakout volume |
| Cup with handle | 2025-11-04 | Breakout on 2026-01-28 over the pivot ₹368.00 on volume +4.6% vs normal; last close ₹388.80, +5.7% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, breakout volume |
| Double bottom | 2025-12-30 | Breakout on 2026-01-28 over the pivot ₹367.05 on volume +4.6% vs normal; last close ₹388.80, +5.9% from the pivot | no | clear uptrend, depth, base length, breakout volume |
| Flat base | 2025-12-30 | Breakout on 2026-01-28 over the pivot ₹368.00 on volume +4.6% vs normal; last close ₹388.80, +5.7% from the pivot | no | clear uptrend, flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
