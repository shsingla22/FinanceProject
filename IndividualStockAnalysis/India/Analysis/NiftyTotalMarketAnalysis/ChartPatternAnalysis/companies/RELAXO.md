# RELAXO — Relaxo Footwears Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 18 sessions; pivot ₹308.55 is 16.8% above the last close ₹264.25 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, on top, second length, market new lows.

![weekly chart with the general market](../charts/RELAXO.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -35.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹264.25 | ₹454.70 | ₹236.50 | 41.9% | ₹280.26 | ₹333.98 | 158,162 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-11 | ₹298.85 |
| top +3% | 2026-11-11 | ₹308.55 |
| 2nd base low | 2026-11-30 | ₹263.10 |
| Pivot | 2026-11-11 | ₹308.55 |
| Last close | 2026-12-07 | ₹264.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-14): the left peak is 32.8% under the year's high ₹454.75 (2025-10-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-14): up 29.3% from ₹236.50 (2026-03-30) to ₹305.75 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 6.7%, 11.8%, 6.1%, 6.9%, 1.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 12.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 2 such down week(s) (2026-11-20, 2026-12-04) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-11 over ₹298.25 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.5% over that pivot, to ₹308.55 on 2026-11-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹263.10 is 11.8% under the first base's pivot ₹298.25 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 18 sessions (3.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-14 | Breakout on 2026-11-11 over the pivot ₹298.25 on volume +89.0% vs normal; last close ₹264.25, -11.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Base on top of base | 2026-06-25 | Breakout on 2026-07-17 over the pivot ₹426.00 on volume +2407.7% vs normal; last close ₹264.25, -38.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-02-03 | Breakout on 2026-06-17 over the pivot ₹358.00 on volume -6.5% vs normal; last close ₹264.25, -26.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half, no wedge, breakout volume |
| Base on top of base | 2026-05-29 | Breakout on 2026-06-17 over the pivot ₹358.00 on volume -6.5% vs normal; last close ₹264.25, -26.2% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, breakout volume |
| Flat base | 2026-04-16 | Breakout on 2026-05-29 over the pivot ₹318.00 on volume +7875.8% vs normal; last close ₹264.25, -16.9% from the pivot — since fallen below the base's last low | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
