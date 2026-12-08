# KPIGREEN — KPI Green Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 46 sessions; pivot ₹386.90 is 24.1% above the last close ₹311.85.** Does not qualify — fails clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/KPIGREEN.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -26.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹311.85 | ₹514.00 | ₹271.90 | 39.3% | ₹310.49 | ₹347.51 | 2,759,897 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹419.90 | 2026-07-16 | ₹419.90 |
| cup low −35% ₹271.90 | 2026-09-16 | ₹271.90 |
| Pivot | 2026-09-30 | ₹386.90 |
| Last close | 2026-12-07 | ₹311.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.4% under the year's high ₹563.00 (2025-07-16) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 25.1% from ₹335.65 (2026-03-09) to ₹419.90 (2026-07-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.1%; the stock's usual weekly range 8.5%); ranges 11.3%, 20.0%, 13.6%, 6.5%, 6.3%, 4.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 30.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-25, 2026-10-01, 2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 35.2% from the left peak ₹419.90 (2026-07-16) to the low ₹271.90 (2026-09-16) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 35.2% deep | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 35.2% against the Nifty 500's 5.6% over the same weeks: 6.3x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 6 of the cup's 12 weekly closes (50.0%) in its lower third (≤ ₹321.23) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.7 months, 2026-07-16 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 46 sessions (9.2 weeks) from 2026-09-30 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹273.10 on 2026-11-02, 14.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 24.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹273.10 against the base's midpoint ₹345.90 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹273.10 against the 10-week average ₹305.46 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 29.4% from the pivot ₹386.90 (a big base: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹386.90 is 7.9% below the left peak ₹419.90 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-30 | Handle forming for 19 sessions; pivot ₹364.40 is 16.9% above the last close ₹311.85 | no | clear uptrend, vs market, base length, upper half, above 10wk, handle drop |
| Cup with handle | 2026-11-09 | Handle forming for 11 sessions; pivot ₹341.25 is 9.4% above the last close ₹311.85 | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk |
| Double bottom | 2026-07-16 | Right side of the W forming for 99 sessions; pivot ₹386.90 is 24.1% above the last close ₹311.85 | no | clear uptrend, prior uptrend, vs market |
| Flat base | 2026-11-09 | Flat base forming for 19 sessions; pivot ₹364.40 is 16.9% above the last close ₹311.85 | no | clear uptrend, flat length, flat depth |
| Cup with handle | 2025-12-31 | Breakout on 2026-05-06 over the pivot ₹474.80 on volume +849.9% vs normal; last close ₹311.85, -34.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded |
| Base on top of base | 2026-04-17 | Breakout on 2026-05-06 over the pivot ₹474.80 on volume +849.9% vs normal; last close ₹311.85, -34.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows |
| Flat base | 2026-03-12 | Breakout on 2026-04-15 over the pivot ₹431.30 on volume -9.8% vs normal; last close ₹311.85, -27.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
