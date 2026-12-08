# UNOMINDA — UNO Minda Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-05 over the pivot ₹1,307.50 on volume +791.4% vs normal; last close ₹1,419.90, +8.6% from the pivot.** Does not qualify — fails on top.

![weekly chart with the general market](../charts/UNOMINDA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +8.5%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,419.90 | ₹1,446.30 | ₹994.00 | 1.8% | ₹1,262.31 | ₹1,203.29 | 1,049,285 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-03 | ₹1,210.00 |
| top +9% | 2026-08-07 | ₹1,292.10 |
| 2nd base low | 2026-10-23 | ₹1,030.00 |
| Pivot | 2026-09-01 | ₹1,307.50 |
| Breakout | 2026-11-05 | ₹1,335.00 |
| Last close | 2026-12-07 | ₹1,419.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-01-05): the left peak is 2.0% under the year's high ₹1,382.00 (2025-10-07); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-01-05): up 76.5% from ₹767.60 (2025-04-07) to ₹1,355.00 (2026-01-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 10.4%, 3.9%, 3.4%, 8.1%, 7.3%, 20.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 39.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-03 over ₹1,189.70 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.6% over that pivot, to ₹1,292.10 on 2026-08-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,030.00 is 13.4% under the first base's pivot ₹1,189.70 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 61 sessions (12.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-05 the stock did not close at a 52-week high; the Nifty 500 stood 3.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +791.4% against the 50-day average on 2026-11-05 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,335.00, +2.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-01-05 | Breakout on 2026-08-03 over the pivot ₹1,189.70 on volume +10.5% vs normal; last close ₹1,419.90, +19.3% from the pivot | no | base length, second bottom, breakout volume |
| Base on top of base | 2026-05-08 | Breakout on 2026-08-03 over the pivot ₹1,189.70 on volume +10.5% vs normal; last close ₹1,419.90, +19.3% from the pivot (the same base also meets the flat base rules) | no | on top, market new lows, breakout volume |
| Base on top of base | 2026-07-09 | Breakout on 2026-08-03 over the pivot ₹1,188.00 on volume +10.5% vs normal; last close ₹1,419.90, +19.5% from the pivot | no | clear uptrend, second length, market new lows, breakout volume |
| Double bottom | 2026-05-08 | Breakout on 2026-07-09 over the pivot ₹1,136.80 on volume +8.1% vs normal; last close ₹1,419.90, +24.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Cup with handle | 2026-02-12 | Breakout on 2026-05-08 over the pivot ₹1,165.00 on volume +9.8% vs normal; last close ₹1,419.90, +21.9% from the pivot | no | upper half, above 10wk, no wedge, breakout volume |
| Ascending base | 2026-03-10 | Breakout on 2026-05-08 over the pivot ₹1,165.00 on volume +9.8% vs normal; last close ₹1,419.90, +21.9% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
