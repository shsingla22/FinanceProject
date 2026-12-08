# HONAUT — Honeywell Automation India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-06-18 over the pivot ₹37,150.00 on volume -51.2% vs normal; last close ₹29,190.00, -21.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, breakout volume.

![weekly chart with the general market](../charts/HONAUT.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -17.8%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹29,190.00 | ₹41,495.00 | ₹26,220.00 | 29.6% | ₹30,462.50 | ₹34,562.50 | 4,526 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-05-21 | ₹34,965.00 |
| top +8% | 2026-05-21 | ₹35,735.00 |
| 2nd base low | 2026-05-25 | ₹34,000.00 |
| Pivot | 2026-06-17 | ₹37,150.00 |
| Breakout | 2026-06-18 | ₹37,170.00 |
| Last close | 2026-12-07 | ₹29,190.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-03): the left peak is 16.6% under the year's high ₹41,542.55 (2025-01-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-03): up 13.3% from ₹30,590.00 (2026-01-28) to ₹34,645.00 (2026-02-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.0%; the stock's usual weekly range 4.9%); ranges 23.7%, 7.0%, 5.6%, 6.6%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 41.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-22); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-05-21 over ₹33,100.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.0% over that pivot, to ₹35,735.00 on 2026-05-21 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹34,000.00 is 2.7% above the first base's pivot ₹33,100.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 19 sessions (3.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-06-18 the stock did not close at a 52-week high; the Nifty 500 stood 3.7% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -51.2% against the 50-day average on 2026-06-18 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹37,170.00, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-03 | Breakout on 2026-05-21 over the pivot ₹33,100.00 on volume +2507.2% vs normal; last close ₹29,190.00, -11.8% from the pivot | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk, handle drop |
| Flat base | 2026-04-20 | Breakout on 2026-05-21 over the pivot ₹33,100.00 on volume +2507.2% vs normal; last close ₹29,190.00, -11.8% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
