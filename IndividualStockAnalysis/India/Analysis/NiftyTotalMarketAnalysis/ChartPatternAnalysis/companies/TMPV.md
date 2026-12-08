# TMPV — Tata Motors Passenger Vehicles Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 18 sessions; pivot ₹301.85 is 15.8% above the last close ₹260.65 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, on top, second length, market new lows.

![weekly chart with the general market](../charts/TMPV.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -28.4%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹260.65 | ₹408.00 | ₹251.50 | 36.1% | ₹272.35 | ₹315.58 | 11,580,038 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹293.70 |
| top +4% | 2026-11-11 | ₹301.00 |
| 2nd base low | 2026-11-19 | ₹251.50 |
| Pivot | 2026-11-12 | ₹301.85 |
| Last close | 2026-12-07 | ₹260.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-15): the left peak is 28.5% under the year's high ₹447.81 (2025-10-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-15): up 8.8% from ₹294.30 (2026-03-30) to ₹320.15 (2026-09-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 5.1%, 8.1%, 4.8%, 6.9%, 1.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 10.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-05 over ₹290.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.7% over that pivot, to ₹301.00 on 2026-11-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹251.50 is 13.4% under the first base's pivot ₹290.40 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 18 sessions (3.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-15 | Breakout on 2026-11-05 over the pivot ₹290.40 on volume +73.4% vs normal; last close ₹260.65, -10.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom |
| Cup with handle | 2026-02-27 | Breakout on 2026-05-25 over the pivot ₹367.95 on volume -1.7% vs normal; last close ₹260.65, -29.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, upper half, no wedge, breakout volume |
| Flat base | 2026-04-22 | Breakout on 2026-05-25 over the pivot ₹367.95 on volume -1.7% vs normal; last close ₹260.65, -29.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, breakout volume |
| Base on top of base | 2026-02-11 | Breakout on 2026-02-26 over the pivot ₹387.50 on volume +27.9% vs normal; last close ₹260.65, -32.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume |
| Cup with handle | 2026-01-05 | Breakout on 2026-02-11 over the pivot ₹384.60 on volume -8.0% vs normal; last close ₹260.65, -32.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, rounded, base length, no wedge, breakout volume |
| Flat base | 2026-01-05 | Breakout on 2026-02-11 over the pivot ₹384.60 on volume -8.0% vs normal; last close ₹260.65, -32.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, breakout volume |
| Double bottom | 2026-01-05 | Breakout on 2026-02-02 over the pivot ₹359.70 on volume +68.8% vs normal; last close ₹260.65, -27.5% from the pivot | no | clear uptrend, prior uptrend, depth, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
