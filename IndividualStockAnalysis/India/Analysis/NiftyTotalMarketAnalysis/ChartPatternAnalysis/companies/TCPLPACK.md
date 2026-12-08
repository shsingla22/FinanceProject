# TCPLPACK — TCPL PACKAGING LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 39 sessions; pivot ₹4,735.10 is 5.4% above the last close ₹4,491.60 (the same base also meets the flat base rules).** Does not qualify — fails on top, market new lows.

![weekly chart with the general market](../charts/TCPLPACK.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 941). It ranks 941 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +42.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,491.60 | ₹4,735.10 | ₹2,200.00 | 5.1% | ₹4,352.12 | ₹3,680.63 | 14,106 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-12 | ₹4,417.00 |
| top +5% | 2026-10-12 | ₹4,501.40 |
| 2nd base low | 2026-10-23 | ₹3,744.50 |
| Pivot | 2026-12-04 | ₹4,735.10 |
| Last close | 2026-12-07 | ₹4,491.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-12): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-12): up 100.5% from ₹2,200.00 (2026-03-23) to ₹4,410.90 (2026-08-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 13.3%, 7.9%, 7.6%, 5.9%, 12.8%, 4.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 57.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-10-12 over ₹4,290.80 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.9% over that pivot, to ₹4,501.40 on 2026-10-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,744.50 is 12.7% under the first base's pivot ₹4,290.80 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 39 sessions (7.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-12 | Breakout on 2026-10-12 over the pivot ₹4,290.80 on volume +138.6% vs normal; last close ₹4,491.60, +4.7% from the pivot | no | vs market, base length, second bottom |
| Base on top of base | 2026-08-12 | Breakout on 2026-10-12 over the pivot ₹4,410.90 on volume +138.6% vs normal; last close ₹4,491.60, +1.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance |
| Base on top of base | 2026-07-21 | Breakout on 2026-08-11 over the pivot ₹3,470.00 on volume +890.6% vs normal; last close ₹4,491.60, +29.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Saucer with handle | 2025-10-20 | Breakout on 2026-07-14 over the pivot ₹3,200.00 on volume +794.6% vs normal; last close ₹4,491.60, +40.4% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, vs market, upper half |
| Base on top of base | 2026-06-19 | Breakout on 2026-07-14 over the pivot ₹3,200.00 on volume +794.6% vs normal; last close ₹4,491.60, +40.4% from the pivot | no | clear uptrend, second length, market new lows |
| Flat base | 2026-05-07 | Breakout on 2026-06-19 over the pivot ₹2,925.00 on volume +254.1% vs normal; last close ₹4,491.60, +53.6% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-05-07 | Breakout on 2026-06-16 over the pivot ₹2,654.00 on volume +736.4% vs normal; last close ₹4,491.60, +69.2% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
