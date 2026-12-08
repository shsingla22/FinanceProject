# SMARTWORKS — Smartworks Coworking Spaces Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-21 over the pivot ₹517.70 on volume -17.8% vs normal; last close ₹490.70, -5.2% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, market new lows, breakout volume.

![weekly chart with the general market](../charts/SMARTWORKS.png)

**The market around it.** It ranks 761 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +5.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹490.70 | ₹567.90 | ₹361.50 | 13.6% | ₹490.21 | ₹489.54 | 159,472 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-15 | ₹469.90 |
| top +5% | 2026-06-16 | ₹491.85 |
| 2nd base low | 2026-07-08 | ₹450.05 |
| Pivot | 2026-08-20 | ₹517.70 |
| Breakout | 2026-08-21 | ₹523.25 |
| Last close | 2026-12-07 | ₹490.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-08): the left peak is 22.5% under the year's high ₹619.00 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-08): up 32.7% from ₹361.50 (2026-03-30) to ₹479.70 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 5.5%, 12.9%, 6.6%, 6.5%, 6.7%, 8.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 27.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19, 2026-07-24); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-06-15 over ₹469.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.8% over that pivot, to ₹491.85 on 2026-06-16 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹450.05 is 4.1% under the first base's pivot ₹469.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 47 sessions (9.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-21 the stock did not close at a 52-week high; the Nifty 500 stood 2.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -17.8% against the 50-day average on 2026-08-21 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹523.25, +1.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-05-14 | Breakout on 2026-08-21 over the pivot ₹511.80 on volume -17.8% vs normal; last close ₹490.70, -4.1% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, breakout volume |
| Cup with handle | 2026-01-02 | Breakout on 2026-06-16 over the pivot ₹479.70 on volume +164.5% vs normal; last close ₹490.70, +2.3% from the pivot | no | clear uptrend, rounded, upper half, no wedge, handle drop |
| Base on top of base | 2026-04-20 | Breakout on 2026-06-16 over the pivot ₹479.70 on volume +164.5% vs normal; last close ₹490.70, +2.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2026-05-08 | Breakout on 2026-06-15 over the pivot ₹469.40 on volume +28.2% vs normal; last close ₹490.70, +4.5% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, breakout volume |
| Flat base | 2026-03-20 | Breakout on 2026-04-16 over the pivot ₹420.00 on volume +118.0% vs normal; last close ₹490.70, +16.8% from the pivot | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
