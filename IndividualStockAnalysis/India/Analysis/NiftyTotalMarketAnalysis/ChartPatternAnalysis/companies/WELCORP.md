# WELCORP — Welspun Corp Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-03 over the pivot ₹1,700.00 on volume -33.8% vs normal; last close ₹2,391.40, +40.7% from the pivot.** Does not qualify — fails second length, market new lows, breakout volume.

![weekly chart with the general market](../charts/WELCORP.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +177.4%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,391.40 | ₹2,900.00 | ₹710.00 | 17.5% | ₹2,363.17 | ₹2,053.36 | 1,309,065 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-25 | ₹1,455.10 |
| top +18% | 2026-07-14 | ₹1,694.80 |
| 2nd base low | 2026-07-24 | ₹1,566.20 |
| Pivot | 2026-07-29 | ₹1,700.00 |
| Breakout | 2026-08-03 | ₹1,715.30 |
| Last close | 2026-12-07 | ₹2,391.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-04): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-04): up 101.0% from ₹710.00 (2026-02-02) to ₹1,427.00 (2026-06-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 7.8%, 6.1%, 6.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 59.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-10); 1 such down week(s) (2026-07-17) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-06-25 over ₹1,439.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +17.8% over that pivot, to ₹1,694.80 on 2026-07-14 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,566.20 is 8.8% above the first base's pivot ₹1,439.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-03 the stock closed at a 52-week high; the Nifty 500 stood 1.2% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -33.8% against the 50-day average on 2026-08-03 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,715.30, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-04 | Breakout on 2026-06-25 over the pivot ₹1,439.00 on volume +74.5% vs normal; last close ₹2,391.40, +66.2% from the pivot | no | flat length |
| Base on top of base | 2026-02-05 | Breakout on 2026-04-07 over the pivot ₹869.80 on volume +17.7% vs normal; last close ₹2,391.40, +174.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume |
| Flat base | 2025-12-29 | Breakout on 2026-02-05 over the pivot ₹829.90 on volume +23.7% vs normal; last close ₹2,391.40, +188.2% from the pivot | no | clear uptrend, prior uptrend, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
