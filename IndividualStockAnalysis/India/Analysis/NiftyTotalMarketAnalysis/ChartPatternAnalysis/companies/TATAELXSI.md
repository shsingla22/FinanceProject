# TATAELXSI — Tata Elxsi Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-07 over the pivot ₹3,967.90 on volume +734.2% vs normal; last close ₹4,071.00, +2.6% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows.

![weekly chart with the general market](../charts/TATAELXSI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -20.5%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,071.00 | ₹5,950.00 | ₹2,996.00 | 31.6% | ₹3,778.84 | ₹3,745.40 | 494,998 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹3,920.00 |
| top +1% | 2026-11-05 | ₹3,953.00 |
| 2nd base low | 2026-11-19 | ₹3,638.70 |
| Pivot | 2026-11-06 | ₹3,967.90 |
| Breakout | 2026-12-07 | ₹4,071.00 |
| Last close | 2026-12-07 | ₹4,071.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-10): the left peak is 37.2% under the year's high ₹6,138.50 (2025-07-31) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-10): up 15.0% from ₹3,353.90 (2026-07-24) to ₹3,857.00 (2026-08-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 6.9%, 4.3%, 7.8%, 3.5%, 5.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 123.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-05 over ₹3,915.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.0% over that pivot, to ₹3,953.00 on 2026-11-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,638.70 is 7.1% under the first base's pivot ₹3,915.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 21 sessions (4.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-07 the stock did not close at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +734.2% against the 50-day average on 2026-12-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,071.00, +2.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-10 | Breakout on 2026-11-05 over the pivot ₹3,915.00 on volume +13.3% vs normal; last close ₹4,071.00, +4.0% from the pivot | no | clear uptrend, prior uptrend, shakeout, no wedge, breakout volume |
| Cup with handle | 2025-10-27 | Breakout on 2026-01-07 over the pivot ₹5,506.50 on volume +944.4% vs normal; last close ₹4,071.00, -26.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2025-07-16 | Breakout on 2026-01-07 over the pivot ₹5,625.00 on volume +944.4% vs normal; last close ₹4,071.00, -27.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2025-09-10 | Breakout on 2026-01-07 over the pivot ₹5,625.00 on volume +944.4% vs normal; last close ₹4,071.00, -27.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, second bottom, handle length, upper half, above 10wk, handle drop |
| Base on top of base | 2025-12-22 | Breakout on 2026-01-07 over the pivot ₹5,506.50 on volume +944.4% vs normal; last close ₹4,071.00, -26.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2025-10-27 | Breakout on 2025-12-19 over the pivot ₹5,269.00 on volume +561.4% vs normal; last close ₹4,071.00, -22.7% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
