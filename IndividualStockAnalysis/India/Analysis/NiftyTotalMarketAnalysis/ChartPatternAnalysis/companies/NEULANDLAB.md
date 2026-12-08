# NEULANDLAB — Neuland Laboratories Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-08 over the pivot ₹23,881.00 on volume +22.2% vs normal; last close ₹22,220.00, -7.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails short advance, second length, market new lows, breakout volume.

![weekly chart with the general market](../charts/NEULANDLAB.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +34.0%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹22,220.00 | ₹24,225.00 | ₹11,500.00 | 8.3% | ₹20,619.10 | ₹20,295.70 | 54,618 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-29 | ₹19,697.00 |
| top +24% | 2026-08-17 | ₹23,843.00 |
| 2nd base low | 2026-09-07 | ₹22,415.00 |
| Pivot | 2026-08-18 | ₹23,881.00 |
| Breakout | 2026-09-08 | ₹23,995.00 |
| Last close | 2026-12-07 | ₹22,220.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-09): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-09): up 74.7% from ₹11,500.00 (2026-03-23) to ₹20,089.00 (2026-07-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 3.9%, 5.3%, 3.5%, 7.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 75.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-29 over ₹19,177.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +24.3% over that pivot, to ₹23,843.00 on 2026-08-17 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹22,415.00 is 16.9% above the first base's pivot ₹19,177.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 16 sessions (3.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-08 the stock closed at a 52-week high; the Nifty 500 stood 4.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +22.2% against the 50-day average on 2026-09-08 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹23,995.00, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-09 | Breakout on 2026-08-06 over the pivot ₹20,099.00 on volume +2127.5% vs normal; last close ₹22,220.00, +10.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-07-09 | Breakout on 2026-07-29 over the pivot ₹19,177.00 on volume -5.9% vs normal; last close ₹22,220.00, +15.9% from the pivot | no | depth, vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume |
| Flat base | 2026-05-13 | Breakout on 2026-07-01 over the pivot ₹18,775.00 on volume -27.4% vs normal; last close ₹22,220.00, +18.3% from the pivot | no | clear uptrend, flat depth, breakout volume |
| Cup with handle | 2026-05-13 | Breakout on 2026-06-23 over the pivot ₹17,684.00 on volume +236.5% vs normal; last close ₹22,220.00, +25.7% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, no wedge |
| Base on top of base | 2026-04-17 | Breakout on 2026-05-04 over the pivot ₹15,491.00 on volume +385.2% vs normal; last close ₹22,220.00, +43.4% from the pivot | no | clear uptrend, second length, market new lows |
| Flat base | 2026-02-09 | Breakout on 2026-04-09 over the pivot ₹14,170.00 on volume +56.2% vs normal; last close ₹22,220.00, +56.8% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
