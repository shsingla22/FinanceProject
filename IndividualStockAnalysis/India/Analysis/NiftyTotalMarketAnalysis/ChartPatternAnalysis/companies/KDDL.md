# KDDL — KDDL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-23 over the pivot ₹4,155.50 on volume +176.5% vs normal; last close ₹4,509.00, +8.5% from the pivot (the same base also meets the flat base rules) (another base of the same kind, from 2026-08-17, broke out the same day).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/KDDL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 839). It ranks 839 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +80.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,509.00 | ₹5,198.00 | ₹1,990.00 | 13.3% | ₹4,145.11 | ₹3,678.97 | 78,040 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-03 | ₹3,463.20 |
| top +11% | 2026-08-04 | ₹3,750.80 |
| 2nd base low | 2026-08-21 | ₹3,510.00 |
| Pivot | 2026-08-05 | ₹4,155.50 |
| Breakout | 2026-09-23 | ₹4,251.90 |
| Last close | 2026-12-07 | ₹4,509.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-24): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-24): up 71.7% from ₹1,990.00 (2026-03-30) to ₹3,416.00 (2026-06-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 15.4%, 6.3%, 4.4%, 4.9%, 4.8%, 11.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 213.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-08-21); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-08-03 over ₹3,390.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.6% over that pivot, to ₹3,750.80 on 2026-08-04 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,510.00 is 3.5% above the first base's pivot ₹3,390.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 35 sessions (7.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-23 the stock closed at a 52-week high; the Nifty 500 stood 4.8% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +176.5% against the 50-day average on 2026-09-23 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,251.90, +2.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-18 | Second base forming for 13 sessions; pivot ₹5,198.00 is 15.3% above the last close ₹4,509.00 | no | short advance, second length, market new lows |
| Base on top of base | 2026-09-23 | Breakout on 2026-11-11 over the pivot ₹4,270.00 on volume +72.3% vs normal; last close ₹4,509.00, +5.6% from the pivot (the same base also meets the flat base rules) | no | on top |
| Double bottom | 2026-08-05 | Breakout on 2026-09-23 over the pivot ₹4,128.50 on volume +176.5% vs normal; last close ₹4,509.00, +9.2% from the pivot | no | vs market, base length |
| Cup with handle | 2026-08-05 | Breakout on 2026-08-17 over the pivot ₹4,021.80 on volume -33.5% vs normal; last close ₹4,509.00, +12.1% from the pivot | no | vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume |
| Cup with handle | 2026-06-24 | Breakout on 2026-08-03 over the pivot ₹3,390.00 on volume +7.5% vs normal; last close ₹4,509.00, +33.0% from the pivot | no | depth, vs market, rounded, base length, upper half, breakout volume |
| Double bottom | 2026-06-24 | Breakout on 2026-08-03 over the pivot ₹3,390.00 on volume +7.5% vs normal; last close ₹4,509.00, +33.0% from the pivot | no | depth, vs market, base length, breakout volume |
| Flat base | 2026-06-24 | Breakout on 2026-08-03 over the pivot ₹3,416.00 on volume +7.5% vs normal; last close ₹4,509.00, +32.0% from the pivot | no | breakout volume |
| Base on top of base | 2026-05-21 | Breakout on 2026-06-09 over the pivot ₹2,998.80 on volume -21.8% vs normal; last close ₹4,509.00, +50.4% from the pivot | no | clear uptrend, second length, market new lows, breakout volume |
| Flat base | 2026-04-28 | Breakout on 2026-05-20 over the pivot ₹2,594.90 on volume +1031.4% vs normal; last close ₹4,509.00, +73.8% from the pivot | no | clear uptrend, flat length, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
