# IRB — IRB Infrastructure Developers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹19.17 is 14.8% above the last close ₹16.70.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/IRB.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -22.5%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹16.70 | ₹23.95 | ₹15.68 | 30.3% | ₹17.20 | ₹19.01 | 12,404,773 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹20.60 | 2026-09-10 | ₹20.60 |
| cup low −24% ₹15.68 | 2026-10-30 | ₹15.68 |
| Pivot | 2026-11-12 | ₹19.17 |
| Last close | 2026-12-07 | ₹16.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.0% under the year's high ₹23.95 (2026-05-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 9.8% from ₹18.76 (2026-08-25) to ₹20.60 (2026-09-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 10.5%, 8.6%, 6.0%, 5.4%, 0.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 47.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.9% from the left peak ₹20.60 (2026-09-10) to the low ₹15.68 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.9% against the Nifty 500's 6.6% over the same weeks: 3.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 10 weekly closes (30.0%) in its lower third (≤ ₹17.32) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.9 months, 2026-09-10 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹16.56 on 2026-12-04, 8.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹16.56 against the base's midpoint ₹18.14 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹16.56 against the 10-week average ₹17.23 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 13.6% from the pivot ₹19.17 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹19.17 is 6.9% below the left peak ₹20.60 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-12 | Right side of the W forming for 17 sessions; pivot ₹18.22 is 9.1% above the last close ₹16.70 | no | clear uptrend, prior uptrend, vs market, base length, second bottom |
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹19.17 is 14.8% above the last close ₹16.70 | no | clear uptrend, prior uptrend, flat length, sideways |
| Double bottom | 2026-03-30 | Breakout on 2026-05-21 over the pivot ₹22.53 on volume +2243.5% vs normal; last close ₹16.70, -25.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Base on top of base | 2026-02-10 | Breakout on 2026-05-21 over the pivot ₹22.70 on volume +2243.5% vs normal; last close ₹16.70, -26.4% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, prior uptrend, on top |
| Cup with handle | 2026-02-10 | Breakout on 2026-03-30 over the pivot ₹21.48 on volume +531.2% vs normal; last close ₹16.70, -22.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2025-11-17 | Breakout on 2026-02-09 over the pivot ₹21.68 on volume +49.4% vs normal; last close ₹16.70, -23.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, second bottom, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
