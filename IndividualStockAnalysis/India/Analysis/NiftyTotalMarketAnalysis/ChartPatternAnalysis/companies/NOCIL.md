# NOCIL — NOCIL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-23 over the pivot ₹204.50 on volume +532.5% vs normal; last close ₹131.84, -35.5% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and flat base rules).** Does not qualify — fails clear uptrend, on top.

![weekly chart with the general market](../charts/NOCIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,001). It ranks 1,001 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -22.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹131.84 | ₹211.20 | ₹125.31 | 37.6% | ₹143.55 | ₹161.93 | 782,661 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-04-23 | ₹182.60 |
| top +6% | 2026-04-24 | ₹190.82 |
| 2nd base low | 2026-06-09 | ₹154.31 |
| Pivot | 2026-06-23 | ₹204.50 |
| Breakout | 2026-09-23 | ₹206.30 |
| Last close | 2026-12-07 | ₹131.84 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-03-24): the left peak is 15.3% under the year's high ₹211.00 (2025-06-11) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-03-24): up 42.6% from ₹125.31 (2026-01-27) to ₹178.73 (2026-03-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 5.6%, 5.6%, 6.9%, 15.8%, 9.1%, 13.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-05) traded 15.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-25, 2026-08-07, 2026-09-11); 1 such down week(s) (2026-09-25) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-04-23 over ₹179.30 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.4% over that pivot, to ₹190.82 on 2026-04-24 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹154.31 is 13.9% under the first base's pivot ₹179.30 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 104 sessions (20.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-23 the stock closed at a 52-week high; the Nifty 500 stood 4.8% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +532.5% against the 50-day average on 2026-09-23 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹206.30, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-06-23 | Breakout on 2026-09-08 over the pivot ₹184.00 on volume +781.5% vs normal; last close ₹131.84, -28.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge, handle drop |
| Double bottom | 2026-06-23 | Breakout on 2026-09-08 over the pivot ₹184.00 on volume +781.5% vs normal; last close ₹131.84, -28.3% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Double bottom | 2026-05-05 | Breakout on 2026-06-22 over the pivot ₹176.80 on volume +3963.8% vs normal; last close ₹131.84, -25.4% from the pivot | no | clear uptrend, vs market, base length |
| Base on top of base | 2026-03-23 | Breakout on 2026-04-23 over the pivot ₹179.30 on volume -67.1% vs normal; last close ₹131.84, -26.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, breakout volume |
| Flat base | 2026-02-13 | Breakout on 2026-03-23 over the pivot ₹156.80 on volume +17292.7% vs normal; last close ₹131.84, -15.9% from the pivot | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
