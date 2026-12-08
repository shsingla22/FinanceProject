# CASTROLIND — Castrol India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 49 sessions; pivot ₹203.40 is 6.3% above the last close ₹191.38 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/CASTROLIND.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +0.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹191.38 | ₹203.40 | ₹170.10 | 5.9% | ₹191.78 | ₹189.04 | 3,220,072 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-18 | ₹197.14 |
| top +4% | 2026-09-25 | ₹202.10 |
| 2nd base low | 2026-10-26 | ₹184.00 |
| Pivot | 2026-09-28 | ₹203.40 |
| Last close | 2026-12-07 | ₹191.38 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-12-24): the left peak is 19.7% under the year's high ₹251.95 (2025-03-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-12-24): up 24.5% from ₹162.60 (2025-01-28) to ₹202.40 (2025-12-24) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 1.5%; the stock's usual weekly range 2.5%); ranges 5.6%, 2.0%, 1.5%, 0.8%, 2.3%, 1.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 47.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-18, 2026-09-25, 2026-11-08); 1 such down week(s) (2026-10-30) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a saucer with handle broke out on 2026-09-18 over ₹195.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.6% over that pivot, to ₹202.10 on 2026-09-25 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹184.00 is 5.6% under the first base's pivot ₹195.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 49 sessions (9.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-12-24 | Breakout on 2026-09-18 over the pivot ₹195.00 on volume +316.0% vs normal; last close ₹191.38, -1.9% from the pivot | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk |
| Flat base | 2026-08-06 | Breakout on 2026-09-18 over the pivot ₹195.00 on volume +316.0% vs normal; last close ₹191.38, -1.9% from the pivot | no | clear uptrend, prior uptrend |
| Base on top of base | 2026-05-04 | Breakout on 2026-08-05 over the pivot ₹188.95 on volume +1065.8% vs normal; last close ₹191.38, +1.3% from the pivot | no | clear uptrend, prior uptrend, market new lows |
| Cup with handle | 2026-02-19 | Breakout on 2026-05-04 over the pivot ₹185.76 on volume +27.3% vs normal; last close ₹191.38, +3.0% from the pivot | no | clear uptrend, prior uptrend, depth, rounded, base length, shakeout, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
