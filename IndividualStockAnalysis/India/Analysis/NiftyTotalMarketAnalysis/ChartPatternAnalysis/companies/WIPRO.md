# WIPRO — Wipro Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 26 sessions; pivot ₹202.00 is 0.5% above the last close ₹200.90 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows.

![weekly chart with the general market](../charts/WIPRO.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -19.7%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹200.90 | ₹273.10 | ₹156.79 | 26.4% | ₹190.15 | ₹183.29 | 20,059,002 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-30 | ₹198.31 |
| top +1% | 2026-10-30 | ₹198.31 |
| 2nd base low | 2026-11-19 | ₹180.25 |
| Pivot | 2026-11-11 | ₹202.00 |
| Last close | 2026-12-07 | ₹200.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-30): the left peak is 29.9% under the year's high ₹273.10 (2025-12-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-30): up 13.2% from ₹169.00 (2026-07-02) to ₹191.34 (2026-07-30) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.8%; the stock's usual weekly range 4.7%); ranges 4.7%, 4.1%, 9.5%, 5.7%, 3.4%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 100.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-30 over ₹197.25 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +0.5% over that pivot, to ₹198.31 on 2026-10-30 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹180.25 is 8.6% under the first base's pivot ₹197.25 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 26 sessions (5.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-11 | Breakout on 2026-12-07 over the pivot ₹197.40 on volume +13.5% vs normal; last close ₹200.90, +1.8% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, shakeout, upper half, breakout volume |
| Flat base | 2026-07-30 | Breakout on 2026-10-30 over the pivot ₹197.25 on volume +59.2% vs normal; last close ₹200.90, +1.9% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Double bottom | 2026-04-16 | Breakout on 2026-05-25 over the pivot ₹205.68 on volume +220.8% vs normal; last close ₹200.90, -2.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom |
| Flat base | 2026-03-11 | Breakout on 2026-04-15 over the pivot ₹209.00 on volume +51.2% vs normal; last close ₹200.90, -3.9% from the pivot | no | clear uptrend, prior uptrend, flat length |
| Base on top of base | 2025-06-25 | Breakout on 2025-12-22 over the pivot ₹271.90 on volume +64.1% vs normal; last close ₹200.90, -26.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
