# KAJARIACER — Kajaria Ceramics Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 102 sessions; pivot ₹1,275.00 is 6.0% above the last close ₹1,203.00.** Does not qualify — fails clear uptrend, on top.

![weekly chart with the general market](../charts/KAJARIACER.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +12.0%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,203.00 | ₹1,275.00 | ₹869.60 | 5.7% | ₹1,190.48 | ₹1,186.64 | 524,751 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-13 | ₹1,236.40 |
| top +2% | 2026-07-13 | ₹1,257.50 |
| 2nd base low | 2026-10-29 | ₹1,087.90 |
| Pivot | 2026-08-14 | ₹1,275.00 |
| Last close | 2026-12-07 | ₹1,203.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-28): the left peak is 5.7% under the year's high ₹1,321.90 (2025-08-08); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-28): up 63.0% from ₹764.80 (2025-05-07) to ₹1,246.80 (2026-04-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 9.9%, 3.6%, 5.4%, 6.1%, 5.4%, 1.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 46.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17, 2026-10-01); 1 such down week(s) (2026-10-30) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-13 over ₹1,232.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.0% over that pivot, to ₹1,257.50 on 2026-07-13 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,087.90 is 11.8% under the first base's pivot ₹1,232.90 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 102 sessions (20.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-09 | Breakout on 2026-12-03 over the pivot ₹1,245.90 on volume +43.0% vs normal; last close ₹1,203.00, -3.4% from the pivot | no | flat length |
| Cup with handle | 2026-04-28 | Breakout on 2026-07-13 over the pivot ₹1,232.90 on volume +124.4% vs normal; last close ₹1,203.00, -2.4% from the pivot | no | clear uptrend, vs market, base length, shakeout |
| Flat base | 2026-02-18 | Breakout on 2026-04-08 over the pivot ₹1,013.15 on volume +113.6% vs normal; last close ₹1,203.00, +18.7% from the pivot | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
