# LGBBROSLTD — LG BALAKRISHNAN & BROS

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-02-11 over the pivot ₹1,975.00 on volume +510.3% vs normal; last close ₹1,548.10, -21.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/LGBBROSLTD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 794). It ranks 794 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -18.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,548.10 | ₹2,048.00 | ₹1,445.00 | 24.4% | ₹1,643.96 | ₹1,620.51 | 23,118 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-11-03 | ₹1,615.00 |
| top +19% | 2025-11-10 | ₹1,905.90 |
| 2nd base low | 2026-01-21 | ₹1,620.00 |
| Pivot | 2025-11-25 | ₹1,975.00 |
| Breakout | 2026-02-11 | ₹2,004.90 |
| Last close | 2026-12-07 | ₹1,548.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-09-23): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-09-23): up 35.5% from ₹1,081.00 (2025-04-09) to ₹1,465.00 (2025-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 7.8%, 8.2%, 11.7%, 6.4%, 16.5%, 15.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-01) traded 43.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2025-11-07, 2026-02-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2025-11-03 over ₹1,600.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +19.1% over that pivot, to ₹1,905.90 on 2025-11-10 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,620.00 is 1.2% above the first base's pivot ₹1,600.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 65 sessions (13.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-02-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-02-11 the stock closed at a 52-week high; the Nifty 500 stood 1.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +510.3% against the 50-day average on 2026-02-11 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,004.90, +1.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-26 | Second base forming for 70 sessions; pivot ₹1,800.00 is 16.3% above the last close ₹1,548.10 (the same base also meets the flat base rules) | no | clear uptrend |
| Flat base | 2026-07-03 | Breakout on 2026-08-26 over the pivot ₹1,629.20 on volume +275.0% vs normal; last close ₹1,548.10, -5.0% from the pivot | no | clear uptrend |
| Double bottom | 2025-11-25 | Breakout on 2026-02-11 over the pivot ₹1,953.00 on volume +510.3% vs normal; last close ₹1,548.10, -20.7% from the pivot — since fallen below the base's last low | no | depth, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
