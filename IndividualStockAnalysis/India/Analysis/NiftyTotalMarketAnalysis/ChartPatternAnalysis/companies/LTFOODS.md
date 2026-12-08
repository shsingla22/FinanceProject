# LTFOODS — LT Foods Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 18 sessions; pivot ₹461.35 is 12.9% above the last close ₹408.70.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/LTFOODS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -1.6%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹408.70 | ₹490.70 | ₹333.15 | 16.7% | ₹410.07 | ₹406.75 | 1,030,602 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-11 | ₹430.90 |
| top +1% | 2026-11-11 | ₹432.60 |
| 2nd base low | 2026-12-03 | ₹400.05 |
| Pivot | 2026-11-19 | ₹461.35 |
| Last close | 2026-12-07 | ₹408.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-14): the left peak is 13.0% under the year's high ₹490.70 (2026-08-24) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-14): up 28.2% from ₹333.15 (2026-01-20) to ₹427.00 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 5.1%, 10.8%, 4.2%, 5.7%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 3.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-11 over ₹427.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.3% over that pivot, to ₹432.60 on 2026-11-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹400.05 is 6.3% under the first base's pivot ₹427.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 18 sessions (3.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-14 | Breakout on 2026-11-11 over the pivot ₹427.00 on volume +6.1% vs normal; last close ₹408.70, -4.3% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, breakout volume |
| Double bottom | 2026-03-06 | Breakout on 2026-08-24 over the pivot ₹439.90 on volume +5677.9% vs normal; last close ₹408.70, -7.1% from the pivot | no | clear uptrend, vs market, second bottom |
| Flat base | 2026-05-04 | Breakout on 2026-08-24 over the pivot ₹439.90 on volume +5677.9% vs normal; last close ₹408.70, -7.1% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2025-09-19 | Breakout on 2026-02-13 over the pivot ₹433.75 on volume +49.2% vs normal; last close ₹408.70, -5.8% from the pivot | no | vs market, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
