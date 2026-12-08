# HDFCLIFE — HDFC Life Insurance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 15 sessions; pivot ₹609.75 is 4.0% above the last close ₹586.15 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/HDFCLIFE.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -23.6%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹586.15 | ₹782.20 | ₹508.05 | 25.1% | ₹565.17 | ₹561.50 | 3,572,125 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-11 | ₹573.55 |
| top +8% | 2026-11-16 | ₹609.75 |
| 2nd base low | 2026-11-20 | ₹567.65 |
| Pivot | 2026-11-16 | ₹609.75 |
| Last close | 2026-12-07 | ₹586.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-22): the left peak is 28.8% under the year's high ₹796.90 (2025-09-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-22): up 11.5% from ₹508.70 (2026-09-10) to ₹567.40 (2026-09-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 7.2%, 5.9%, 6.1%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-11 over ₹565.85 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.8% over that pivot, to ₹609.75 on 2026-11-16 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹567.65 is 0.3% above the first base's pivot ₹565.85 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 15 sessions (3.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-23 | Breakout on 2026-11-12 over the pivot ₹588.00 on volume +76.9% vs normal; last close ₹586.15, -0.3% from the pivot | no | clear uptrend, prior uptrend, vs market |
| Double bottom | 2026-09-22 | Breakout on 2026-11-11 over the pivot ₹565.85 on volume -42.9% vs normal; last close ₹586.15, +3.6% from the pivot | no | clear uptrend, prior uptrend, depth, base length, breakout volume |
| Flat base | 2026-09-22 | Breakout on 2026-11-11 over the pivot ₹571.60 on volume -42.9% vs normal; last close ₹586.15, +2.5% from the pivot | no | clear uptrend, prior uptrend, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
