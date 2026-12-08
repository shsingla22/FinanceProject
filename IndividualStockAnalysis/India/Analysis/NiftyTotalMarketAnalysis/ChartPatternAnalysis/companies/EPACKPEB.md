# EPACKPEB — EPACK PREFAB TECHN LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 118 sessions; pivot ₹281.08 is 33.8% above the last close ₹210.14.** Does not qualify — fails clear uptrend, short advance, on top.

![weekly chart with the general market](../charts/EPACKPEB.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,096). It ranks 1,096 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -33.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹210.14 | ₹332.00 | ₹132.17 | 36.7% | ₹215.76 | ₹229.82 | 1,421,591 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-11 | ₹227.27 |
| top +27% | 2026-06-18 | ₹278.80 |
| 2nd base low | 2026-11-06 | ₹190.90 |
| Pivot | 2026-07-14 | ₹281.08 |
| Last close | 2026-12-07 | ₹210.14 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-08): the left peak is 36.9% under the year's high ₹344.00 (2025-11-07) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-08): up 64.2% from ₹132.17 (2026-03-30) to ₹217.00 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.3%; the stock's usual weekly range 10.5%); ranges 14.8%, 9.0%, 6.8%, 5.5%, 18.5%, 6.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 13.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-12, 2026-06-19, 2026-12-04); 1 such down week(s) (2026-08-07) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-06-11 over ₹218.95 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +27.3% over that pivot, to ₹278.80 on 2026-06-18 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹190.90 is 12.8% under the first base's pivot ₹218.95 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 118 sessions (23.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-08 | Breakout on 2026-06-11 over the pivot ₹218.95 on volume +2556.4% vs normal; last close ₹210.14, -4.0% from the pivot | no | clear uptrend, flat length, flat depth |
| Double bottom | 2026-05-08 | Breakout on 2026-06-03 over the pivot ₹204.30 on volume +1828.9% vs normal; last close ₹210.14, +2.9% from the pivot | no | clear uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
