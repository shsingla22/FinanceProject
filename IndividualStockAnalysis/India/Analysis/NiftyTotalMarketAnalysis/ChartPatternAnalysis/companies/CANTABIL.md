# CANTABIL — CANTABIL RETAIL LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 109 sessions; pivot ₹282.30 is 1.2% above the last close ₹278.89 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, short advance.

![weekly chart with the general market](../charts/CANTABIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,184). It ranks 1,184 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +11.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹278.89 | ₹321.50 | ₹208.50 | 13.2% | ₹255.82 | ₹242.89 | 191,753 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-18 | ₹229.25 |
| top +22% | 2026-07-02 | ₹278.00 |
| 2nd base low | 2026-10-05 | ₹220.00 |
| Pivot | 2026-12-07 | ₹282.30 |
| Last close | 2026-12-07 | ₹278.89 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-16): the left peak is 20.2% under the year's high ₹321.50 (2026-02-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-16): up 20.2% from ₹213.41 (2025-05-07) to ₹256.59 (2026-04-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 7.7%, 9.8%, 8.0%, 6.3%, 11.7%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 33.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 6 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17, 2026-08-21, 2026-11-13, 2026-12-04); 1 such down week(s) (2026-08-07) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-06-18 over ₹227.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +22.2% over that pivot, to ₹278.00 on 2026-07-02 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹220.00 is 3.3% under the first base's pivot ₹227.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 109 sessions (21.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-28 | Breakout on 2026-11-11 over the pivot ₹264.77 on volume +454.5% vs normal; last close ₹278.89, +5.3% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-08-20 | Breakout on 2026-10-28 over the pivot ₹252.10 on volume +29.8% vs normal; last close ₹278.89, +10.6% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, above 10wk, breakout volume |
| Double bottom | 2026-07-02 | Breakout on 2026-10-28 over the pivot ₹255.00 on volume +29.8% vs normal; last close ₹278.89, +9.4% from the pivot | no | clear uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop, breakout volume |
| Double bottom | 2026-08-20 | Breakout on 2026-10-14 over the pivot ₹246.00 on volume +241.3% vs normal; last close ₹278.89, +13.4% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom |
| Flat base | 2026-04-16 | Breakout on 2026-07-02 over the pivot ₹256.59 on volume +2007.2% vs normal; last close ₹278.89, +8.7% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Double bottom | 2026-04-16 | Breakout on 2026-06-18 over the pivot ₹227.50 on volume +36.2% vs normal; last close ₹278.89, +22.6% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Saucer with handle | 2025-02-05 | Breakout on 2026-02-04 over the pivot ₹307.50 on volume +53.4% vs normal; last close ₹278.89, -9.3% from the pivot | no | saucer shallow, vs market, upper half, above 10wk, no wedge |
| Base on top of base | 2026-01-07 | Breakout on 2026-02-04 over the pivot ₹307.50 on volume +53.4% vs normal; last close ₹278.89, -9.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length |
| Flat base | 2025-07-18 | Breakout on 2026-01-07 over the pivot ₹293.50 on volume +199.0% vs normal; last close ₹278.89, -5.0% from the pivot | no | clear uptrend, flat depth |
| Cup with handle | 2025-09-22 | Breakout on 2025-12-31 over the pivot ₹272.90 on volume +686.7% vs normal; last close ₹278.89, +2.2% from the pivot | no | clear uptrend, vs market, upper half, above 10wk |
| Double bottom | 2025-07-18 | Breakout on 2025-12-31 over the pivot ₹272.90 on volume +686.7% vs normal; last close ₹278.89, +2.2% from the pivot | no | clear uptrend, vs market, second bottom, upper half, above 10wk |
| Base on top of base | 2025-12-08 | Breakout on 2025-12-31 over the pivot ₹272.90 on volume +686.7% vs normal; last close ₹278.89, +2.2% from the pivot (another base of the same kind, from 2025-09-22, broke out the same day) | no | clear uptrend, second length, market new lows |
| Double bottom | 2025-09-22 | Breakout on 2025-12-08 over the pivot ₹262.20 on volume +83.5% vs normal; last close ₹278.89, +6.4% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
