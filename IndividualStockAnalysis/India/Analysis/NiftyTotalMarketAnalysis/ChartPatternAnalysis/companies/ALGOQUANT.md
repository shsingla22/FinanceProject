# ALGOQUANT — ALGOQUANT FINTECH LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-18 over the pivot ₹71.85 on volume +174.0% vs normal; last close ₹74.03, +3.0% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/ALGOQUANT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,171). It ranks 1,171 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +7.1%, Nifty 500 +0.9%, Nifty Microcap 250 +10.7%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹74.03 | ₹87.39 | ₹47.80 | 15.3% | ₹77.10 | ₹67.88 | 1,809,527 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-16 | ₹65.14 |
| top +9% | 2026-07-24 | ₹70.00 |
| 2nd base low | 2026-08-31 | ₹62.04 |
| Pivot | 2026-09-17 | ₹71.85 |
| Breakout | 2026-09-18 | ₹72.27 |
| Last close | 2026-12-07 | ₹74.03 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-12): the left peak is 9.2% under the year's high ₹71.01 (2026-01-06) | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-12): up 34.9% from ₹47.80 (2026-03-23) to ₹64.50 (2026-05-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 6.4%; the stock's usual weekly range 10.7%); ranges 7.7%, 5.4%, 7.6%, 5.2%, 6.0%, 17.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 89.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-07-16 over ₹64.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.5% over that pivot, to ₹70.00 on 2026-07-24 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹62.04 is 3.8% under the first base's pivot ₹64.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 39 sessions (7.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-18 the stock closed at a 52-week high; the Nifty 500 stood 5.2% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +174.0% against the 50-day average on 2026-09-18 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹72.27, +0.6% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-17 | Second base forming for 14 sessions; pivot ₹87.39 is 18.0% above the last close ₹74.03 | no | second length, market new lows |
| Base on top of base | 2026-09-18 | Breakout on 2026-11-02 over the pivot ₹78.24 on volume -10.4% vs normal; last close ₹74.03, -5.4% from the pivot (the same base also meets the flat base rules) | no | breakout volume |
| Double bottom | 2026-08-03 | Breakout on 2026-09-17 over the pivot ₹69.00 on volume +57.0% vs normal; last close ₹74.03, +7.3% from the pivot | no | vs market, base length |
| Flat base | 2026-05-12 | Breakout on 2026-07-16 over the pivot ₹64.50 on volume +233.6% vs normal; last close ₹74.03, +14.8% from the pivot | no | flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
