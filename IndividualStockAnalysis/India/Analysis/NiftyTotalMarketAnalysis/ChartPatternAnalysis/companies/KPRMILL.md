# KPRMILL — K.P.R. Mill Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 15 sessions; pivot ₹1,252.30 is 3.3% above the last close ₹1,212.20.** Does not qualify — fails clear uptrend, second length, market new lows.

![weekly chart with the general market](../charts/KPRMILL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +16.2%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,212.20 | ₹1,334.00 | ₹796.10 | 9.1% | ₹1,145.73 | ₹1,116.59 | 344,303 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-03 | ₹1,160.00 |
| top +6% | 2026-11-16 | ₹1,217.90 |
| 2nd base low | 2026-11-25 | ₹1,164.10 |
| Pivot | 2026-12-07 | ₹1,252.30 |
| Last close | 2026-12-07 | ₹1,212.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-31): the left peak is 10.2% under the year's high ₹1,334.00 (2026-06-24) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-31): up 50.5% from ₹796.10 (2026-03-12) to ₹1,197.90 (2026-08-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 7.5%, 5.5%, 5.4%, 5.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 73.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20, 2026-11-27); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-03 over ₹1,154.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.5% over that pivot, to ₹1,217.90 on 2026-11-16 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,164.10 is 0.8% above the first base's pivot ₹1,154.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 15 sessions (3.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-31 | Breakout on 2026-11-16 over the pivot ₹1,206.50 on volume +130.9% vs normal; last close ₹1,212.20, +0.5% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-08-31 | Breakout on 2026-11-03 over the pivot ₹1,154.40 on volume -16.5% vs normal; last close ₹1,212.20, +5.0% from the pivot | no | clear uptrend, base length, second bottom, breakout volume |
| Ascending base | 2026-01-21 | Breakout on 2026-10-30 over the pivot ₹1,110.00 on volume +305.1% vs normal; last close ₹1,212.20, +9.2% from the pivot | no | clear uptrend, prior uptrend |
| Double bottom | 2026-06-24 | Breakout on 2026-08-31 over the pivot ₹1,174.00 on volume +33.5% vs normal; last close ₹1,212.20, +3.3% from the pivot | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk, no wedge, handle drop, breakout volume |
| Base on top of base | 2026-06-03 | Breakout on 2026-06-18 over the pivot ₹1,123.00 on volume +1625.1% vs normal; last close ₹1,212.20, +7.9% from the pivot | no | clear uptrend, second length, market new lows |
| Double bottom | 2025-11-19 | Breakout on 2026-06-01 over the pivot ₹989.15 on volume +226.8% vs normal; last close ₹1,212.20, +22.5% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-01 over the pivot ₹989.15 on volume +226.8% vs normal; last close ₹1,212.20, +22.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-02-03 | Breakout on 2026-05-04 over the pivot ₹936.90 on volume -37.2% vs normal; last close ₹1,212.20, +29.4% from the pivot | no | clear uptrend, breakout volume |
| Flat base | 2026-03-12 | Breakout on 2026-05-04 over the pivot ₹946.50 on volume -37.2% vs normal; last close ₹1,212.20, +28.1% from the pivot | no | clear uptrend, prior uptrend, flat depth, sideways, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
