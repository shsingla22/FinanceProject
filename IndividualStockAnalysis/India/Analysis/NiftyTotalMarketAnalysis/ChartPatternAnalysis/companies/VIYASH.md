# VIYASH — Viyash Scientific Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹259.00 is 10.4% above the last close ₹234.63.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/VIYASH.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +6.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹234.63 | ₹298.00 | ₹178.13 | 21.3% | ₹229.97 | ₹250.19 | 2,390,715 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹259.00 | 2026-11-13 | ₹259.00 |
| low −14% | 2026-12-02 | ₹222.80 |
| Pivot | 2026-11-13 | ₹259.00 |
| Last close | 2026-12-07 | ₹234.63 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.1% under the year's high ₹298.00 (2026-07-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.4% from ₹178.13 (2026-03-23) to ₹259.00 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 9.5%, 8.8%, 5.5%, 6.1%, 3.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 14.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.0% from the base's high ₹259.00 to its low ₹222.80 (2026-12-02) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +7.9% from the double bottom pivot ₹240.00 (breakout 2026-05-20) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-20 | Breakout on 2026-07-01 over the pivot ₹278.90 on volume +113.5% vs normal; last close ₹234.63, -15.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | short advance, market new lows |
| Double bottom | 2026-05-27 | Breakout on 2026-06-22 over the pivot ₹270.90 on volume +133.9% vs normal; last close ₹234.63, -13.4% from the pivot | no | vs market, base length |
| Double bottom | 2025-11-19 | Breakout on 2026-05-20 over the pivot ₹240.00 on volume +2626.0% vs normal; last close ₹234.63, -2.2% from the pivot | no | vs market |
| Cup with handle | 2026-02-26 | Breakout on 2026-05-06 over the pivot ₹216.48 on volume +268.0% vs normal; last close ₹234.63, +8.4% from the pivot | no | base length, upper half |
| Flat base | 2025-12-23 | Breakout on 2026-02-12 over the pivot ₹222.80 on volume +162.2% vs normal; last close ₹234.63, +5.3% from the pivot | no | clear uptrend, flat depth |
| Cup with handle | 2025-12-23 | Breakout on 2026-02-03 over the pivot ₹211.39 on volume +45.4% vs normal; last close ₹234.63, +11.0% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
