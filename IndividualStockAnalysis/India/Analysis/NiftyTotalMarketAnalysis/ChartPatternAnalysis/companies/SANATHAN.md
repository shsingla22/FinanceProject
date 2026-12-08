# SANATHAN — SANATHAN TEXTILES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 50 sessions; pivot ₹617.45 is 2.9% above the last close ₹600.25 (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/SANATHAN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 888). It ranks 888 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +27.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹600.25 | ₹617.45 | ₹352.60 | 2.8% | ₹549.91 | ₹486.32 | 163,866 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-09 | ₹480.35 |
| top +15% | 2026-09-24 | ₹544.30 |
| 2nd base low | 2026-10-23 | ₹474.50 |
| Pivot | 2026-11-17 | ₹617.45 |
| Last close | 2026-12-07 | ₹600.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-12): the left peak is 7.2% under the year's high ₹551.95 (2025-09-12); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-12): up 45.2% from ₹352.60 (2026-03-30) to ₹512.00 (2026-08-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 16.3%, 10.5%, 9.6%, 8.2%, 7.6%, 8.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 29.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-11, 2026-09-25, 2026-10-16); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-09-09 over ₹473.75 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.9% over that pivot, to ₹544.30 on 2026-09-24 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹474.50 is 0.2% above the first base's pivot ₹473.75 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 50 sessions (10.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-22 | Breakout on 2026-09-24 over the pivot ₹512.00 on volume +655.7% vs normal; last close ₹600.25, +17.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top |
| Cup with handle | 2026-08-12 | Breakout on 2026-09-23 over the pivot ₹492.70 on volume +405.6% vs normal; last close ₹600.25, +21.8% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-08-12 | Breakout on 2026-09-09 over the pivot ₹473.75 on volume +212.5% vs normal; last close ₹600.25, +26.7% from the pivot | no | vs market, base length, second bottom |
| Flat base | 2026-04-28 | Breakout on 2026-07-22 over the pivot ₹487.00 on volume +166.6% vs normal; last close ₹600.25, +23.3% from the pivot | no | clear uptrend, flat depth |
| Base on top of base | 2026-06-22 | Breakout on 2026-07-21 over the pivot ₹460.00 on volume +293.8% vs normal; last close ₹600.25, +30.5% from the pivot | no | clear uptrend, market new lows |
| Cup with handle | 2026-04-28 | Breakout on 2026-06-19 over the pivot ₹438.00 on volume +51.6% vs normal; last close ₹600.25, +37.0% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk |
| Cup with handle | 2026-02-03 | Breakout on 2026-04-27 over the pivot ₹456.45 on volume +402.5% vs normal; last close ₹600.25, +31.5% from the pivot | no | clear uptrend, rounded, base length, upper half, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
