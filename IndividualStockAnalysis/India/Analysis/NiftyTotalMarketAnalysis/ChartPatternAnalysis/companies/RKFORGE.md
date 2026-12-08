# RKFORGE — Ramkrishna Forgings Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-12 over the pivot ₹772.80 on volume +127.5% vs normal; last close ₹820.25, +6.1% from the pivot.** Does not qualify — fails clear uptrend, short advance.

![weekly chart with the general market](../charts/RKFORGE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +52.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹820.25 | ₹830.00 | ₹460.15 | 1.2% | ₹727.25 | ₹670.65 | 967,140 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-27 | ₹625.45 |
| top +26% | 2026-08-10 | ₹763.50 |
| 2nd base low | 2026-10-26 | ₹571.10 |
| Pivot | 2026-08-19 | ₹772.80 |
| Breakout | 2026-11-12 | ₹785.60 |
| Last close | 2026-12-07 | ₹820.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-05): the left peak is 8.6% under the year's high ₹691.50 (2025-06-30); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-05): up 37.3% from ₹460.15 (2026-03-23) to ₹632.00 (2026-05-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 8.4%, 4.1%, 19.6%, 17.4%, 9.3%, 12.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 56.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-10-30, 2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-27 over ₹607.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +25.8% over that pivot, to ₹763.50 on 2026-08-10 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹571.10 is 5.9% under the first base's pivot ₹607.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 65 sessions (13.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-12 the stock closed at a 52-week high; the Nifty 500 stood 1.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +127.5% against the 50-day average on 2026-11-12 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹785.60, +1.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-05 | Breakout on 2026-07-29 over the pivot ₹641.00 on volume +47.6% vs normal; last close ₹820.25, +28.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Cup with handle | 2026-05-05 | Breakout on 2026-07-27 over the pivot ₹607.00 on volume +1342.9% vs normal; last close ₹820.25, +35.1% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| Base on top of base | 2026-06-12 | Breakout on 2026-07-27 over the pivot ₹607.00 on volume +1342.9% vs normal; last close ₹820.25, +35.1% from the pivot | no | clear uptrend, market new lows |
| Double bottom | 2026-05-05 | Breakout on 2026-06-12 over the pivot ₹584.50 on volume +14.3% vs normal; last close ₹820.25, +40.3% from the pivot | no | clear uptrend, vs market, base length, breakout volume |
| Double bottom | 2025-06-30 | Breakout on 2026-04-28 over the pivot ₹583.90 on volume +890.9% vs normal; last close ₹820.25, +40.5% from the pivot | no | clear uptrend, prior uptrend, base length, middle |
| Double bottom | 2025-11-13 | Breakout on 2026-02-03 over the pivot ₹542.60 on volume +349.0% vs normal; last close ₹820.25, +51.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Flat base | 2026-01-02 | Breakout on 2026-02-03 over the pivot ₹542.60 on volume +349.0% vs normal; last close ₹820.25, +51.2% from the pivot | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
