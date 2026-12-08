# IKS — Inventurus Knowledge Solutions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-23 over the pivot ₹1,933.00 on volume +499.8% vs normal; last close ₹1,589.80, -17.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/IKS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -6.7%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,589.80 | ₹1,970.00 | ₹1,262.00 | 19.3% | ₹1,649.98 | ₹1,725.73 | 158,622 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-01 | ₹1,800.20 |
| top +10% | 2026-07-10 | ₹1,933.00 |
| 2nd base low | 2026-08-07 | ₹1,686.40 |
| Pivot | 2026-07-10 | ₹1,933.00 |
| Breakout | 2026-09-23 | ₹1,937.80 |
| Last close | 2026-12-07 | ₹1,589.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-11): the left peak is 8.1% under the year's high ₹1,929.00 (2025-02-25); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-11): up 43.3% from ₹1,236.80 (2025-04-07) to ₹1,772.50 (2026-02-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.1%); ranges 6.0%, 5.5%, 5.0%, 6.7%, 4.9%, 11.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 58.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03, 2026-09-25); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-01 over ₹1,764.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +9.5% over that pivot, to ₹1,933.00 on 2026-07-10 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,686.40 is 4.4% under the first base's pivot ₹1,764.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 52 sessions (10.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-23 the stock closed at a 52-week high; the Nifty 500 stood 4.8% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +499.8% against the 50-day average on 2026-09-23 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,937.80, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-23 | Right side of the W forming for 51 sessions; pivot ₹1,799.10 is 13.2% above the last close ₹1,589.80 | no | vs market, base length |
| Double bottom | 2026-07-10 | Breakout on 2026-09-23 over the pivot ₹1,907.40 on volume +499.8% vs normal; last close ₹1,589.80, -16.7% from the pivot | no | vs market, base length |
| Cup with handle | 2026-02-11 | Breakout on 2026-07-01 over the pivot ₹1,764.90 on volume +389.2% vs normal; last close ₹1,589.80, -9.9% from the pivot | no | handle length, no wedge, handle drop |
| Cup with handle | 2026-05-11 | Breakout on 2026-07-01 over the pivot ₹1,758.00 on volume +389.2% vs normal; last close ₹1,589.80, -9.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, no wedge |
| Flat base | 2026-05-11 | Breakout on 2026-07-01 over the pivot ₹1,764.90 on volume +389.2% vs normal; last close ₹1,589.80, -9.9% from the pivot | no | clear uptrend |
| Cup with handle | 2025-06-17 | Breakout on 2025-12-22 over the pivot ₹1,727.10 on volume +61.2% vs normal; last close ₹1,589.80, -7.9% from the pivot | no | clear uptrend, vs market, upper half, above 10wk |
| Base on top of base | 2025-10-31 | Breakout on 2025-12-22 over the pivot ₹1,727.10 on volume +61.2% vs normal; last close ₹1,589.80, -7.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
