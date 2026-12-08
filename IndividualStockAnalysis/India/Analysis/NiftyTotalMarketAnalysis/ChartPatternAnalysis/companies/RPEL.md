# RPEL — RAGHAV PRODUCTIVITY ENH L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-04 over the pivot ₹2,050.90 on volume +95.2% vs normal; last close ₹2,127.60, +3.7% from the pivot.** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/RPEL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 663). Its size segment is the Nifty Microcap 250. Over the last year: the stock +108.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,127.60 | ₹2,138.00 | ₹561.30 | 0.5% | ₹1,854.47 | ₹1,548.95 | 111,713 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-04 | ₹1,808.80 |
| top +11% | 2026-11-13 | ₹1,987.90 |
| 2nd base low | 2026-11-19 | ₹1,824.40 |
| Pivot | 2026-11-17 | ₹2,050.90 |
| Breakout | 2026-12-04 | ₹2,058.80 |
| Last close | 2026-12-07 | ₹2,127.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-14): the left peak is 0.4% under the year's high ₹1,943.70 (2026-09-04); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-14): up 244.7% from ₹561.30 (2026-03-30) to ₹1,935.00 (2026-10-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 6.3%; the stock's usual weekly range 10.5%); ranges 9.9%, 12.2%, 5.6%, 8.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 46.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-04 over ₹1,795.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.7% over that pivot, to ₹1,987.90 on 2026-11-13 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,824.40 is 1.6% above the first base's pivot ₹1,795.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-04 the stock closed at a 52-week high; the Nifty 500 stood 1.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +95.2% against the 50-day average on 2026-12-04 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,058.80, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-04 | Breakout on 2026-11-13 over the pivot ₹1,935.00 on volume +205.9% vs normal; last close ₹2,127.60, +10.0% from the pivot | no | vs market, base length, second bottom |
| Cup with handle | 2026-10-14 | Breakout on 2026-11-04 over the pivot ₹1,795.00 on volume -51.9% vs normal; last close ₹2,127.60, +18.5% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Flat base | 2026-07-16 | Breakout on 2026-08-13 over the pivot ₹1,371.80 on volume +160.2% vs normal; last close ₹2,127.60, +55.1% from the pivot | no | flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
