# NUVOCO — Nuvoco Vistas Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 11 sessions; pivot ₹375.25 is 7.5% above the last close ₹348.95.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/NUVOCO.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -2.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹348.95 | ₹398.00 | ₹276.25 | 12.3% | ₹342.17 | ₹334.15 | 486,036 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-20 | ₹358.50 |
| top +6% | 2026-11-20 | ₹375.25 |
| 2nd base low | 2026-12-04 | ₹345.60 |
| Pivot | 2026-11-20 | ₹375.25 |
| Last close | 2026-12-07 | ₹348.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-04): the left peak is 25.7% under the year's high ₹477.50 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-04): up 28.4% from ₹276.25 (2026-03-24) to ₹354.80 (2026-09-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 10.7%, 5.0%, 7.1%, 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 4.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-20 over ₹353.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.2% over that pivot, to ₹375.25 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹345.60 is 2.2% under the first base's pivot ₹353.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-04 | Breakout on 2026-11-20 over the pivot ₹353.50 on volume +3067.0% vs normal; last close ₹348.95, -1.3% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-07-15 | Breakout on 2026-11-20 over the pivot ₹353.50 on volume +3067.0% vs normal; last close ₹348.95, -1.3% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, no wedge |
| Double bottom | 2026-09-04 | Breakout on 2026-11-20 over the pivot ₹353.50 on volume +3067.0% vs normal; last close ₹348.95, -1.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, no wedge |
| Ascending base | 2026-09-04 | Breakout on 2026-11-20 over the pivot ₹354.80 on volume +3067.0% vs normal; last close ₹348.95, -1.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Base on top of base | 2026-05-29 | Breakout on 2026-07-15 over the pivot ₹365.75 on volume +5352.2% vs normal; last close ₹348.95, -4.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows |
| Base on top of base | 2026-05-07 | Breakout on 2026-05-29 over the pivot ₹340.00 on volume +910.5% vs normal; last close ₹348.95, +2.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-02-11 | Breakout on 2026-05-07 over the pivot ₹318.00 on volume +871.4% vs normal; last close ₹348.95, +9.7% from the pivot | no | clear uptrend, prior uptrend, upper half, above 10wk |
| Flat base | 2026-04-15 | Breakout on 2026-05-07 over the pivot ₹318.00 on volume +871.4% vs normal; last close ₹348.95, +9.7% from the pivot | no | clear uptrend, prior uptrend, flat length |
| Double bottom | 2025-12-26 | Breakout on 2026-02-11 over the pivot ₹354.20 on volume +6.6% vs normal; last close ₹348.95, -1.5% from the pivot | no | clear uptrend, depth, base length, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
