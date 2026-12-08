# SHAILY — Shaily Engineering Plastics Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 81 sessions; pivot ₹3,615.20 is 5.7% above the last close ₹3,420.10.** Does not qualify — fails short advance.

![weekly chart with the general market](../charts/SHAILY.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +30.6%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,420.10 | ₹3,615.20 | ₹1,770.90 | 5.4% | ₹3,184.69 | ₹3,088.61 | 164,679 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-24 | ₹2,969.70 |
| top +22% | 2026-08-11 | ₹3,615.20 |
| 2nd base low | 2026-10-23 | ₹2,712.10 |
| Pivot | 2026-08-11 | ₹3,615.20 |
| Last close | 2026-12-07 | ₹3,420.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-10): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-10): up 110.6% from ₹1,535.90 (2025-08-08) to ₹3,233.90 (2026-06-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 5.8%; the stock's usual weekly range 9.7%); ranges 10.0%, 4.3%, 5.1%, 18.9%, 5.6%, 2.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 87.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 1 such down week(s) (2026-09-25) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-07-24 over ₹2,956.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +22.3% over that pivot, to ₹3,615.20 on 2026-08-11 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,712.10 is 8.3% under the first base's pivot ₹2,956.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 81 sessions (16.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-09 | Breakout on 2026-11-26 over the pivot ₹3,245.00 on volume +1662.8% vs normal; last close ₹3,420.10, +5.4% from the pivot | no | vs market, base length, upper half, above 10wk, no wedge, handle drop |
| Double bottom | 2026-10-30 | Breakout on 2026-11-26 over the pivot ₹3,199.70 on volume +1662.8% vs normal; last close ₹3,420.10, +6.9% from the pivot | no | clear uptrend, vs market, base length |
| Flat base | 2026-10-30 | Breakout on 2026-11-26 over the pivot ₹3,245.00 on volume +1662.8% vs normal; last close ₹3,420.10, +5.4% from the pivot | no | clear uptrend, flat length |
| Double bottom | 2026-08-11 | Breakout on 2026-09-08 over the pivot ₹3,406.30 on volume -45.0% vs normal; last close ₹3,420.10, +0.4% from the pivot | no | vs market, base length, second bottom, breakout volume |
| Flat base | 2026-06-10 | Breakout on 2026-08-06 over the pivot ₹3,233.90 on volume +119.7% vs normal; last close ₹3,420.10, +5.8% from the pivot | no | flat depth |
| Double bottom | 2026-06-10 | Breakout on 2026-07-24 over the pivot ₹2,956.00 on volume -44.4% vs normal; last close ₹3,420.10, +15.7% from the pivot | no | vs market, base length, breakout volume |
| Base on top of base | 2026-05-14 | Breakout on 2026-05-29 over the pivot ₹2,836.90 on volume +69.1% vs normal; last close ₹3,420.10, +20.6% from the pivot | no | second length, market new lows |
| Double bottom | 2025-11-17 | Breakout on 2026-04-29 over the pivot ₹2,505.10 on volume +12.6% vs normal; last close ₹3,420.10, +36.5% from the pivot | no | breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
