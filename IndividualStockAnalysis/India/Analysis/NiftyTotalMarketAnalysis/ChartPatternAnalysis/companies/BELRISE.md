# BELRISE — Belrise Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-02-11 over the pivot ₹190.10 on volume +75.0% vs normal; last close ₹239.58, +26.0% from the pivot (the same base also meets the base on top of base and ascending base and flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/BELRISE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +45.5%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹239.58 | ₹268.20 | ₹154.21 | 10.7% | ₹227.46 | ₹231.61 | 4,961,499 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-09-19 | ₹157.00 |
| top +2% | 2025-09-19 | ₹159.90 |
| 2nd base low | 2025-11-04 | ₹142.59 |
| Pivot | 2026-01-02 | ₹190.10 |
| Breakout | 2026-02-11 | ₹191.81 |
| Last close | 2026-12-07 | ₹239.58 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-08-19): only 58 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-08-19): only 58 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.7%; the stock's usual weekly range 9.5%); ranges 9.6%, 6.6%, 7.4%, 10.5%, 13.6%, 7.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-11-07) traded 50.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2025-11-14, 2025-12-26); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2025-09-19 over ₹156.91 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.9% over that pivot, to ₹159.90 on 2025-09-19 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹142.59 is 9.1% under the first base's pivot ₹156.91 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 98 sessions (19.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-02-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-02-11 the stock closed at a 52-week high; the Nifty 500 stood 1.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +75.0% against the 50-day average on 2026-02-11 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹191.81, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-22 | Breakout on 2026-08-10 over the pivot ₹252.00 on volume +37.5% vs normal; last close ₹239.58, -4.9% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Double bottom | 2026-06-25 | Breakout on 2026-08-03 over the pivot ₹239.70 on volume +12.4% vs normal; last close ₹239.58, -0.1% from the pivot | no | vs market, base length, second bottom, breakout volume |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-09 over the pivot ₹223.50 on volume +699.3% vs normal; last close ₹239.58, +7.2% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk |
| Flat base | 2026-05-08 | Breakout on 2026-06-09 over the pivot ₹228.80 on volume +699.3% vs normal; last close ₹239.58, +4.7% from the pivot | no | flat length |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-07 over the pivot ₹226.30 on volume +12.9% vs normal; last close ₹239.58, +5.9% from the pivot (the same base also meets the ascending base rules) | no | second length, market new lows, breakout volume |
| Cup with handle | 2026-03-10 | Breakout on 2026-04-09 over the pivot ₹200.40 on volume +83.8% vs normal; last close ₹239.58, +19.6% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Base on top of base | 2026-03-06 | Breakout on 2026-04-09 over the pivot ₹200.90 on volume +83.8% vs normal; last close ₹239.58, +19.3% from the pivot (the same base also meets the flat base rules) | no | on top |
| Cup with handle | 2026-01-02 | Breakout on 2026-03-06 over the pivot ₹193.74 on volume +103.4% vs normal; last close ₹239.58, +23.7% from the pivot | no | vs market, rounded, base length |
| Base on top of base | 2026-02-11 | Breakout on 2026-03-06 over the pivot ₹193.74 on volume +103.4% vs normal; last close ₹239.58, +23.7% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
