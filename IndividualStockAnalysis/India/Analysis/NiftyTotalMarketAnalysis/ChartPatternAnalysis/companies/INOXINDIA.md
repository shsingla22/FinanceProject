# INOXINDIA — INOX India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 69 sessions; pivot ₹2,371.40 is 2.3% above the last close ₹2,319.10.** Does not qualify — fails on top.

![weekly chart with the general market](../charts/INOXINDIA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +101.5%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,319.10 | ₹2,371.40 | ₹1,068.20 | 2.2% | ₹2,054.72 | ₹1,976.01 | 298,620 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-27 | ₹2,177.90 |
| top +11% | 2026-08-27 | ₹2,224.00 |
| 2nd base low | 2026-11-04 | ₹1,806.00 |
| Pivot | 2026-12-04 | ₹2,371.40 |
| Last close | 2026-12-07 | ₹2,319.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-22): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-22): up 99.0% from ₹1,065.00 (2025-08-18) to ₹2,119.80 (2026-07-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 10.5%, 5.4%, 13.7%, 5.4%, 10.0%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 24.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-28, 2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-08-27 over ₹2,010.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.6% over that pivot, to ₹2,224.00 on 2026-08-27 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,806.00 is 10.1% under the first base's pivot ₹2,010.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 69 sessions (13.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-22 | Breakout on 2026-08-27 over the pivot ₹2,010.00 on volume +1431.5% vs normal; last close ₹2,319.10, +15.4% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| Base on top of base | 2026-06-22 | Breakout on 2026-08-27 over the pivot ₹2,119.80 on volume +1431.5% vs normal; last close ₹2,319.10, +9.4% from the pivot (the same base also meets the flat base rules) | no | short advance, market new lows |
| Base on top of base | 2026-04-22 | Breakout on 2026-06-08 over the pivot ₹1,615.90 on volume +389.1% vs normal; last close ₹2,319.10, +43.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, market new lows |
| Double bottom | 2025-07-02 | Breakout on 2026-04-10 over the pivot ₹1,263.50 on volume +798.9% vs normal; last close ₹2,319.10, +83.5% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Double bottom | 2025-09-18 | Breakout on 2026-04-10 over the pivot ₹1,260.00 on volume +798.9% vs normal; last close ₹2,319.10, +84.1% from the pivot | no | depth, vs market, base length |
| Flat base | 2026-02-16 | Breakout on 2026-03-25 over the pivot ₹1,230.00 on volume +236.5% vs normal; last close ₹2,319.10, +88.5% from the pivot | no | clear uptrend |
| Ascending base | 2026-01-08 | Breakout on 2026-03-25 over the pivot ₹1,215.00 on volume +236.5% vs normal; last close ₹2,319.10, +90.9% from the pivot | no | three pullbacks |
| Double bottom | 2025-11-17 | Breakout on 2026-03-24 over the pivot ₹1,201.00 on volume +64.5% vs normal; last close ₹2,319.10, +93.1% from the pivot | no | vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
