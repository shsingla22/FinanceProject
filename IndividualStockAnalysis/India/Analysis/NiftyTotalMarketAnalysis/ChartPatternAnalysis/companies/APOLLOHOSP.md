# APOLLOHOSP — Apollo Hospitals Enterprise Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-05-08 over the pivot ₹7,878.50 on volume +123.1% vs normal; last close ₹9,348.00, +18.7% from the pivot (the same base also meets the base on top of base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/APOLLOHOSP.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +28.3%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹9,348.00 | ₹9,412.50 | ₹6,696.50 | 0.7% | ₹8,600.85 | ₹8,653.48 | 634,224 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-11 | ₹7,507.00 |
| top +4% | 2026-02-25 | ₹7,800.00 |
| 2nd base low | 2026-03-23 | ₹7,080.00 |
| Pivot | 2026-04-28 | ₹7,878.50 |
| Breakout | 2026-05-08 | ₹8,097.00 |
| Last close | 2026-12-07 | ₹9,348.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-10-23): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-10-23): up 35.0% from ₹6,001.00 (2025-03-03) to ₹8,099.50 (2025-10-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.3%; the stock's usual weekly range 3.8%); ranges 6.0%, 4.6%, 4.0%, 3.2%, 4.2%, 5.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 91.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-02-11 over ₹7,488.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.2% over that pivot, to ₹7,800.00 on 2026-02-25 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹7,080.00 is 5.4% under the first base's pivot ₹7,488.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 46 sessions (9.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-05-08 the stock closed at a 52-week high; the Nifty 500 stood 4.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +123.1% against the 50-day average on 2026-05-08 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹8,097.00, +2.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-20 | Second base forming for 11 sessions; pivot ₹9,412.50 is 0.7% above the last close ₹9,348.00 | no | second length, market new lows |
| Ascending base | 2026-01-07 | Breakout on 2026-11-20 over the pivot ₹9,070.50 on volume +155.4% vs normal; last close ₹9,348.00, +3.1% from the pivot (the same base also meets the flat base rules) | no | prior uptrend |
| Cup with handle | 2026-09-23 | Breakout on 2026-11-16 over the pivot ₹8,696.00 on volume +11.9% vs normal; last close ₹9,348.00, +7.5% from the pivot | no | vs market, rounded, base length, shakeout, above 10wk, no wedge, breakout volume |
| Flat base | 2026-08-04 | Breakout on 2026-09-23 over the pivot ₹9,050.00 on volume +27.2% vs normal; last close ₹9,348.00, +3.3% from the pivot | no | breakout volume |
| Base on top of base | 2026-07-03 | Breakout on 2026-08-04 over the pivot ₹9,049.00 on volume -23.6% vs normal; last close ₹9,348.00, +3.3% from the pivot | no | prior uptrend, market new lows, breakout volume |
| Flat base | 2026-06-10 | Breakout on 2026-07-03 over the pivot ₹8,770.00 on volume -6.5% vs normal; last close ₹9,348.00, +6.6% from the pivot | no | prior uptrend, flat length, breakout volume |
| Cup with handle | 2026-02-27 | Breakout on 2026-04-15 over the pivot ₹7,621.00 on volume +1.0% vs normal; last close ₹9,348.00, +22.7% from the pivot | no | depth, rounded, base length, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-02-27 | Breakout on 2026-04-15 over the pivot ₹7,621.00 on volume +1.0% vs normal; last close ₹9,348.00, +22.7% from the pivot | no | depth, base length, second bottom, upper half, above 10wk, no wedge, breakout volume |
| Cup with handle | 2025-10-23 | Breakout on 2026-02-18 over the pivot ₹7,640.00 on volume -9.5% vs normal; last close ₹9,348.00, +22.4% from the pivot | no | vs market, shakeout, no wedge, breakout volume |
| Double bottom | 2025-10-23 | Breakout on 2026-02-11 over the pivot ₹7,488.00 on volume +305.6% vs normal; last close ₹9,348.00, +24.8% from the pivot | no | vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
