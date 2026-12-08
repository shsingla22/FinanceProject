# PAGEIND — Page Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-06-24 over the pivot ₹40,490.00 on volume +44.4% vs normal; last close ₹31,895.00, -21.2% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows.

![weekly chart with the general market](../charts/PAGEIND.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -14.7%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹31,895.00 | ₹43,855.00 | ₹29,805.00 | 27.3% | ₹33,342.00 | ₹36,741.50 | 37,483 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-05-19 | ₹38,700.00 |
| top +1% | 2026-05-19 | ₹38,850.00 |
| 2nd base low | 2026-06-02 | ₹36,585.00 |
| Pivot | 2026-05-22 | ₹40,490.00 |
| Breakout | 2026-06-24 | ₹40,885.00 |
| Last close | 2026-12-07 | ₹31,895.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-20): the left peak is 23.9% under the year's high ₹50,590.00 (2025-06-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-20): up 29.2% from ₹29,805.00 (2026-03-16) to ₹38,500.00 (2026-04-20) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 4.9%); ranges 10.8%, 6.6%, 6.5%, 4.7%, 4.0%, 6.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-05) traded 73.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-22); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-05-19 over ₹38,500.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +0.9% over that pivot, to ₹38,850.00 on 2026-05-19 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹36,585.00 is 5.0% under the first base's pivot ₹38,500.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 25 sessions (5.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-06-24 the stock did not close at a 52-week high; the Nifty 500 stood 4.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +44.4% against the 50-day average on 2026-06-24 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹40,885.00, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-20 | Breakout on 2026-05-19 over the pivot ₹38,500.00 on volume +98.7% vs normal; last close ₹31,895.00, -17.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Flat base | 2026-02-05 | Breakout on 2026-04-15 over the pivot ₹36,480.00 on volume +150.9% vs normal; last close ₹31,895.00, -12.6% from the pivot | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
