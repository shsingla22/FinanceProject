# LAURUSLABS — Laurus Labs Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-06-23 over the pivot ₹1,457.00 on volume +94.9% vs normal; last close ₹2,752.00, +88.9% from the pivot.** Does not qualify — fails short advance, second length, market new lows.

![weekly chart with the general market](../charts/LAURUSLABS.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +167.3%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,752.00 | ₹2,765.00 | ₹917.95 | 0.5% | ₹2,340.92 | ₹1,899.07 | 2,394,331 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-05-04 | ₹1,166.40 |
| top +27% | 2026-06-05 | ₹1,450.10 |
| 2nd base low | 2026-06-16 | ₹1,342.90 |
| Pivot | 2026-06-08 | ₹1,457.00 |
| Breakout | 2026-06-23 | ₹1,481.00 |
| Last close | 2026-12-07 | ₹2,752.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-01-07): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-01-07): up 127.7% from ₹501.15 (2025-01-27) to ₹1,141.00 (2026-01-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 6.4%, 6.0%, 5.8%, 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-19) traded 103.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-08, 2026-05-15); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-05-04 over ₹1,144.85 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +26.7% over that pivot, to ₹1,450.10 on 2026-06-05 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,342.90 is 17.3% above the first base's pivot ₹1,144.85 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-06-23 the stock closed at a 52-week high; the Nifty 500 stood 4.5% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +94.9% against the 50-day average on 2026-06-23 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,481.00, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-16 | Breakout on 2026-05-04 over the pivot ₹1,144.85 on volume +180.2% vs normal; last close ₹2,752.00, +140.4% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows |
| Double bottom | 2026-01-07 | Breakout on 2026-04-15 over the pivot ₹1,103.55 on volume +1.3% vs normal; last close ₹2,752.00, +149.4% from the pivot | no | vs market, second bottom, breakout volume |
| Base on top of base | 2025-11-17 | Breakout on 2025-12-19 over the pivot ₹1,040.20 on volume +41.6% vs normal; last close ₹2,752.00, +164.6% from the pivot | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
