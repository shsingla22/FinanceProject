# AIIL — Authum Investment & Infrastructure Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 20 sessions; pivot ₹604.00 is 7.1% above the last close ₹564.10 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, market new lows.

![weekly chart with the general market](../charts/AIIL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +6.8%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹564.10 | ₹683.00 | ₹400.00 | 17.4% | ₹550.25 | ₹540.29 | 189,040 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-08 | ₹589.25 |
| top +3% | 2026-11-08 | ₹595.00 |
| 2nd base low | 2026-12-04 | ₹543.80 |
| Pivot | 2026-11-11 | ₹604.00 |
| Last close | 2026-12-07 | ₹564.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-06): the left peak is 11.0% under the year's high ₹683.00 (2026-01-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-06): up 51.9% from ₹400.00 (2026-03-09) to ₹607.70 (2026-08-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.3%; the stock's usual weekly range 8.8%); ranges 18.2%, 5.5%, 5.6%, 3.3%, 4.4%, 4.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 14.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-08 over ₹575.25 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.4% over that pivot, to ₹595.00 on 2026-11-08 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹543.80 is 5.5% under the first base's pivot ₹575.25 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 20 sessions (4.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-06 | Breakout on 2026-11-08 over the pivot ₹575.25 on volume -43.6% vs normal; last close ₹564.10, -1.9% from the pivot | no | clear uptrend, vs market, second bottom, upper half, above 10wk, no wedge, handle drop, breakout volume |
| Cup with handle | 2026-06-15 | Breakout on 2026-08-06 over the pivot ₹584.85 on volume +323.3% vs normal; last close ₹564.10, -3.5% from the pivot | no | clear uptrend, vs market, base length, shakeout, upper half, no wedge |
| Base on top of base | 2026-06-15 | Breakout on 2026-08-06 over the pivot ₹584.85 on volume +323.3% vs normal; last close ₹564.10, -3.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Flat base | 2026-05-21 | Breakout on 2026-06-15 over the pivot ₹547.00 on volume +950.1% vs normal; last close ₹564.10, +3.1% from the pivot | no | clear uptrend, flat length, flat depth |
| Cup with handle | 2026-03-25 | Breakout on 2026-05-21 over the pivot ₹522.45 on volume -0.5% vs normal; last close ₹564.10, +8.0% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, handle drop, breakout volume |
| Flat base | 2026-04-28 | Breakout on 2026-05-21 over the pivot ₹522.45 on volume -0.5% vs normal; last close ₹564.10, +8.0% from the pivot | no | clear uptrend, flat length, breakout volume |
| Cup with handle | 2025-10-13 | Breakout on 2026-01-13 over the pivot ₹640.52 on volume +588.3% vs normal; last close ₹564.10, -11.9% from the pivot — since fallen below the base's last low | no | vs market, shakeout |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
