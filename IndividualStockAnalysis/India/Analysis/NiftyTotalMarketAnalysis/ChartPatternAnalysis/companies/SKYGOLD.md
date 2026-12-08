# SKYGOLD — SKY GOLD AND DIAMONDS Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 35 sessions; pivot ₹1,083.95 is 17.6% above the last close ₹921.80.** Does not qualify — fails short advance, on top, market new lows.

![weekly chart with the general market](../charts/SKYGOLD.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +176.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹921.80 | ₹1,083.95 | ₹285.00 | 15.0% | ₹942.35 | ₹755.58 | 1,832,246 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-06 | ₹857.65 |
| top +26% | 2026-10-16 | ₹1,074.70 |
| 2nd base low | 2026-10-28 | ₹762.60 |
| Pivot | 2026-10-21 | ₹1,083.95 |
| Last close | 2026-12-07 | ₹921.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-26): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-26): up 235.4% from ₹259.00 (2025-09-30) to ₹868.80 (2026-08-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.5%; the stock's usual weekly range 9.2%); ranges 14.2%, 15.2%, 18.7%, 9.4%, 14.7%, 6.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 62.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09, 2026-10-16); 1 such down week(s) (2026-10-30) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-10-06 over ₹851.95 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +26.1% over that pivot, to ₹1,074.70 on 2026-10-16 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹762.60 is 10.5% under the first base's pivot ₹851.95 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 35 sessions (7.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-26 | Breakout on 2026-10-09 over the pivot ₹901.80 on volume +91.4% vs normal; last close ₹921.80, +2.2% from the pivot | no | flat depth |
| Cup with handle | 2026-08-26 | Breakout on 2026-10-06 over the pivot ₹851.95 on volume +284.1% vs normal; last close ₹921.80, +8.2% from the pivot | no | vs market, rounded, base length, upper half, no wedge |
| Base on top of base | 2026-07-20 | Breakout on 2026-08-03 over the pivot ₹689.90 on volume -24.4% vs normal; last close ₹921.80, +33.6% from the pivot | no | short advance, second length, market new lows, breakout volume |
| Flat base | 2026-06-04 | Breakout on 2026-07-09 over the pivot ₹605.25 on volume +96.1% vs normal; last close ₹921.80, +52.3% from the pivot | no | flat length, flat depth |
| Ascending base | 2026-05-29 | Breakout on 2026-07-09 over the pivot ₹589.00 on volume +96.1% vs normal; last close ₹921.80, +56.5% from the pivot | no | three pullbacks, higher lows, market pullbacks |
| Double bottom | 2026-06-04 | Breakout on 2026-07-02 over the pivot ₹545.75 on volume +53.7% vs normal; last close ₹921.80, +68.9% from the pivot | no | vs market, base length |
| Ascending base | 2026-03-25 | Breakout on 2026-06-02 over the pivot ₹549.90 on volume +138.2% vs normal; last close ₹921.80, +67.6% from the pivot | no | clear uptrend, three pullbacks, market pullbacks |
| Base on top of base | 2025-10-23 | Breakout on 2026-04-15 over the pivot ₹399.70 on volume +56.7% vs normal; last close ₹921.80, +130.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance |
| Double bottom | 2026-02-19 | Breakout on 2026-04-06 over the pivot ₹356.85 on volume +7.7% vs normal; last close ₹921.80, +158.3% from the pivot | no | clear uptrend, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
