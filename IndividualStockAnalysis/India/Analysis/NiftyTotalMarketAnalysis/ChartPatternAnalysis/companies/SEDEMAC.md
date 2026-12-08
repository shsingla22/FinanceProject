# SEDEMAC — SEDEMAC MECHATRONICS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-25 over the pivot ₹3,368.90 on volume +342.7% vs normal; last close ₹3,342.80, -0.8% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/SEDEMAC.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 450). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +130.4%, Nifty 500 +10.0%, Nifty Smallcap 250 +18.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,342.80 | ₹3,650.00 | ₹1,413.10 | 8.4% | ₹3,188.49 | ₹2,939.67 | 208,184 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-11 | ₹3,096.20 |
| top +12% | 2026-08-17 | ₹3,273.50 |
| 2nd base low | 2026-09-07 | ₹2,794.80 |
| Pivot | 2026-08-21 | ₹3,368.90 |
| Breakout | 2026-09-25 | ₹3,444.90 |
| Last close | 2026-12-07 | ₹3,342.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-24): the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-24): up 110.7% from ₹1,413.10 (2026-03-12) to ₹2,977.70 (2026-06-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 6.0%; the stock's usual weekly range 10.0%); ranges 6.9%, 10.3%, 13.6%, 7.4%, 10.7%, 16.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 51.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-09-25); 1 such down week(s) (2026-09-04) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-11 over ₹2,934.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.6% over that pivot, to ₹3,273.50 on 2026-08-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,794.80 is 4.7% under the first base's pivot ₹2,934.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 28 sessions (5.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-25 the stock closed at a 52-week high; the Nifty 500 stood 6.2% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +342.7% against the 50-day average on 2026-09-25 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹3,444.90, +2.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-28 | Second base forming for 48 sessions; pivot ₹3,650.00 is 9.2% above the last close ₹3,342.80 | no | on top |
| Double bottom | 2026-06-24 | Breakout on 2026-08-11 over the pivot ₹2,934.00 on volume +83.8% vs normal; last close ₹3,342.80, +13.9% from the pivot | no | vs market, base length, second bottom |
| Flat base | 2026-06-24 | Breakout on 2026-08-11 over the pivot ₹2,999.00 on volume +83.8% vs normal; last close ₹3,342.80, +11.5% from the pivot | yes | — |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
