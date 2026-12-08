# SAREGAMA — Saregama India Ltd

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 23 sessions; pivot ₹693.40 is 17.7% above the last close ₹589.35.** Does not qualify — fails market new lows.

![weekly chart with the general market](../charts/SAREGAMA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +49.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹589.35 | ₹693.40 | ₹307.05 | 15.0% | ₹580.21 | ₹517.40 | 1,264,171 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-04 | ₹636.80 |
| top +14% | 2026-11-04 | ₹652.90 |
| 2nd base low | 2026-12-07 | ₹587.65 |
| Pivot | 2026-11-18 | ₹693.40 |
| Last close | 2026-12-07 | ₹589.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-05): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-05): up 87.1% from ₹307.05 (2026-03-09) to ₹574.50 (2026-08-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 20.4%, 5.9%, 5.4%, 10.5%, 5.1%, 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 6.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-04 over ₹574.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.6% over that pivot, to ₹652.90 on 2026-11-04 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹587.65 is 2.3% above the first base's pivot ₹574.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 23 sessions (4.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-05 | Breakout on 2026-11-04 over the pivot ₹574.50 on volume +5470.9% vs normal; last close ₹589.35, +2.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Ascending base | 2026-06-01 | Breakout on 2026-07-28 over the pivot ₹519.80 on volume -61.5% vs normal; last close ₹589.35, +13.4% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, breakout volume |
| Saucer with handle | 2025-09-18 | Breakout on 2026-07-20 over the pivot ₹509.90 on volume -47.6% vs normal; last close ₹589.35, +15.6% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, vs market, breakout volume |
| Flat base | 2026-06-29 | Breakout on 2026-07-20 over the pivot ₹509.90 on volume -47.6% vs normal; last close ₹589.35, +15.6% from the pivot | no | clear uptrend, flat length, breakout volume |
| Base on top of base | 2026-05-15 | Breakout on 2026-06-01 over the pivot ₹443.00 on volume +377.5% vs normal; last close ₹589.35, +33.0% from the pivot (the same base also meets the ascending base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Flat base | 2026-02-11 | Breakout on 2026-05-14 over the pivot ₹375.00 on volume +9038.3% vs normal; last close ₹589.35, +57.2% from the pivot | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
