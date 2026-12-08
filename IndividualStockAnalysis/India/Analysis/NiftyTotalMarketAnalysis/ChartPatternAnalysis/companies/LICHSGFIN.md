# LICHSGFIN — LIC Housing Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 14 sessions; pivot ₹625.80 is 2.2% above the last close ₹612.55.** Does not qualify — fails prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/LICHSGFIN.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +11.2%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹612.55 | ₹625.80 | ₹458.90 | 2.1% | ₹560.56 | ₹546.20 | 3,584,785 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-12 | ₹579.00 |
| top +10% | 2026-11-17 | ₹623.30 |
| 2nd base low | 2026-12-03 | ₹582.25 |
| Pivot | 2026-11-20 | ₹625.80 |
| Last close | 2026-12-07 | ₹612.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-04): the left peak is 3.1% under the year's high ₹598.20 (2026-05-11); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-04): up 26.3% from ₹458.90 (2026-03-23) to ₹579.40 (2026-09-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 7.0%, 5.6%, 6.4%, 2.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 62.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-12 over ₹568.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +9.7% over that pivot, to ₹623.30 on 2026-11-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹582.25 is 2.5% above the first base's pivot ₹568.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-11 | Breakout on 2026-11-16 over the pivot ₹598.20 on volume +91.5% vs normal; last close ₹612.55, +2.4% from the pivot | no | clear uptrend, flat depth |
| Base on top of base | 2026-09-04 | Breakout on 2026-11-13 over the pivot ₹581.50 on volume -1.5% vs normal; last close ₹612.55, +5.3% from the pivot | no | clear uptrend, prior uptrend, on top, breakout volume |
| Double bottom | 2026-09-04 | Breakout on 2026-11-12 over the pivot ₹568.00 on volume -33.8% vs normal; last close ₹612.55, +7.8% from the pivot | no | prior uptrend, base length, breakout volume |
| Cup with handle | 2026-06-15 | Breakout on 2026-09-03 over the pivot ₹543.40 on volume +185.6% vs normal; last close ₹612.55, +12.7% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk |
| Base on top of base | 2026-04-21 | Breakout on 2026-05-06 over the pivot ₹568.55 on volume +136.5% vs normal; last close ₹612.55, +7.7% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Base on top of base | 2026-01-02 | Breakout on 2026-04-21 over the pivot ₹551.40 on volume +218.7% vs normal; last close ₹612.55, +11.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Double bottom | 2026-01-05 | Breakout on 2026-02-25 over the pivot ₹541.00 on volume +39.4% vs normal; last close ₹612.55, +13.2% from the pivot | no | clear uptrend, prior uptrend, depth, base length, second bottom, breakout volume |
| Double bottom | 2025-09-19 | Breakout on 2025-12-24 over the pivot ₹538.90 on volume -53.3% vs normal; last close ₹612.55, +13.7% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
