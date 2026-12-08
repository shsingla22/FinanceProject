# ALIVUS — Alivus Life Sciences Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-04 over the pivot ₹1,505.00 on volume +152.4% vs normal; last close ₹1,403.70, -6.7% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/ALIVUS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +55.2%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,403.70 | ₹1,574.00 | ₹819.00 | 10.8% | ₹1,397.50 | ₹1,279.33 | 306,505 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-03 | ₹1,214.40 |
| top +19% | 2026-08-11 | ₹1,418.00 |
| 2nd base low | 2026-10-23 | ₹1,208.10 |
| Pivot | 2026-11-02 | ₹1,505.00 |
| Breakout | 2026-11-04 | ₹1,520.70 |
| Last close | 2026-12-07 | ₹1,403.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-08): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-08): up 45.8% from ₹819.00 (2026-01-22) to ₹1,193.90 (2026-07-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 5.3%, 7.5%, 3.9%, 9.3%, 19.6%, 10.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 35.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-09-04, 2026-10-30, 2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-08-03 over ₹1,193.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +18.8% over that pivot, to ₹1,418.00 on 2026-08-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,208.10 is 1.2% above the first base's pivot ₹1,193.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 58 sessions (11.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-04 the stock closed at a 52-week high; the Nifty 500 stood 5.5% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +152.4% against the 50-day average on 2026-11-04 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,520.70, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-08 | Right side of the W forming for 20 sessions; pivot ₹1,497.90 is 6.7% above the last close ₹1,403.70 | no | depth, vs market, base length |
| Base on top of base | 2026-11-08 | Second base forming for 20 sessions; pivot ₹1,574.00 is 12.1% above the last close ₹1,403.70 (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-08-31 | Breakout on 2026-11-02 over the pivot ₹1,446.00 on volume +498.2% vs normal; last close ₹1,403.70, -2.9% from the pivot | no | base length |
| Base on top of base | 2026-06-30 | Breakout on 2026-08-03 over the pivot ₹1,193.90 on volume +80.1% vs normal; last close ₹1,403.70, +17.6% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-05-11 | Breakout on 2026-06-30 over the pivot ₹1,124.90 on volume +128.3% vs normal; last close ₹1,403.70, +24.8% from the pivot | no | vs market, base length |
| Flat base | 2026-05-11 | Breakout on 2026-06-30 over the pivot ₹1,148.40 on volume +128.3% vs normal; last close ₹1,403.70, +22.2% from the pivot | yes | — |
| Base on top of base | 2026-04-08 | Breakout on 2026-05-06 over the pivot ₹1,096.00 on volume +142.1% vs normal; last close ₹1,403.70, +28.1% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-02-03 | Breakout on 2026-03-25 over the pivot ₹969.90 on volume +52.8% vs normal; last close ₹1,403.70, +44.7% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Flat base | 2026-02-03 | Breakout on 2026-03-25 over the pivot ₹984.40 on volume +52.8% vs normal; last close ₹1,403.70, +42.6% from the pivot | no | clear uptrend, prior uptrend |
| Base on top of base | 2025-12-15 | Breakout on 2026-01-28 over the pivot ₹928.00 on volume +10.0% vs normal; last close ₹1,403.70, +51.3% from the pivot | no | clear uptrend, prior uptrend, on top, breakout volume |
| Double bottom | 2025-11-17 | Breakout on 2025-12-15 over the pivot ₹910.15 on volume -45.0% vs normal; last close ₹1,403.70, +54.2% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
