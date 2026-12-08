# MAHASTEEL — MAHAMAYA STEEL INDS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 30 sessions; pivot ₹1,560.00 is 26.0% above the last close ₹1,238.20.** Does not qualify — fails short advance, market new lows.

![weekly chart with the general market](../charts/MAHASTEEL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,174). It ranks 1,174 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +64.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,238.20 | ₹1,560.00 | ₹673.95 | 20.6% | ₹1,346.70 | ₹1,120.22 | 4,875 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-19 | ₹1,292.80 |
| top +22% | 2026-10-26 | ₹1,535.20 |
| 2nd base low | 2026-12-07 | ₹1,222.00 |
| Pivot | 2026-11-13 | ₹1,560.00 |
| Last close | 2026-12-07 | ₹1,238.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-01): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-01): up 329.3% from ₹331.00 (2025-08-29) to ₹1,421.00 (2026-09-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.2%; the stock's usual weekly range 10.4%); ranges 11.2%, 9.8%, 11.7%, 8.0%, 11.7%, 4.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 17.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-10-19 over ₹1,255.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +22.3% over that pivot, to ₹1,535.20 on 2026-10-26 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,222.00 is 2.6% under the first base's pivot ₹1,255.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 30 sessions (6.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-09-01 | Breakout on 2026-10-23 over the pivot ₹1,422.90 on volume +85.4% vs normal; last close ₹1,238.20, -13.0% from the pivot | no | pole gain, flag depth |
| Double bottom | 2026-09-01 | Breakout on 2026-10-19 over the pivot ₹1,255.00 on volume +52.8% vs normal; last close ₹1,238.20, -1.3% from the pivot | no | vs market, base length |
| Base on top of base | 2026-08-04 | Breakout on 2026-08-18 over the pivot ₹1,107.60 on volume +321.5% vs normal; last close ₹1,238.20, +11.8% from the pivot | no | short advance, second length, market new lows |
| Double bottom | 2026-06-01 | Breakout on 2026-07-29 over the pivot ₹889.40 on volume +255.1% vs normal; last close ₹1,238.20, +39.2% from the pivot | no | vs market, base length |
| High tight flag | 2025-11-14 | Breakout on 2025-12-11 over the pivot ₹792.50 on volume -80.8% vs normal; last close ₹1,238.20, +56.2% from the pivot (the same base also meets the flat base rules) | no | pole weeks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
