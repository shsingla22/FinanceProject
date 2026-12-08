# HARSHA — HARSHA ENGINEERS INT LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 61 sessions; pivot ₹484.80 is 13.6% above the last close ₹426.85.** Does not qualify — fails clear uptrend, on top.

![weekly chart with the general market](../charts/HARSHA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 903). It ranks 903 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +10.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹426.85 | ₹484.80 | ₹313.30 | 11.9% | ₹435.22 | ₹429.12 | 102,978 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-31 | ₹455.90 |
| top +4% | 2026-09-08 | ₹468.90 |
| 2nd base low | 2026-10-26 | ₹396.25 |
| Pivot | 2026-10-01 | ₹484.80 |
| Last close | 2026-12-07 | ₹426.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-07): the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-07): up 49.7% from ₹313.30 (2026-03-30) to ₹469.00 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 13.0%, 4.7%, 6.6%, 8.4%, 3.2%, 2.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 54.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04, 2026-09-25); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-08-31 over ₹451.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.0% over that pivot, to ₹468.90 on 2026-09-08 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹396.25 is 12.1% under the first base's pivot ₹451.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 61 sessions (12.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-07 | Breakout on 2026-08-31 over the pivot ₹451.00 on volume +168.0% vs normal; last close ₹426.85, -5.4% from the pivot (another base of the same kind, from 2026-06-18, broke out the same day) | no | clear uptrend, vs market, upper half |
| Double bottom | 2026-05-07 | Breakout on 2026-08-31 over the pivot ₹451.00 on volume +168.0% vs normal; last close ₹426.85, -5.4% from the pivot | no | clear uptrend, vs market, second bottom, upper half |
| Base on top of base | 2026-08-06 | Breakout on 2026-08-31 over the pivot ₹451.00 on volume +168.0% vs normal; last close ₹426.85, -5.4% from the pivot | no | second length, market new lows |
| Double bottom | 2026-06-18 | Breakout on 2026-08-05 over the pivot ₹417.80 on volume -37.3% vs normal; last close ₹426.85, +2.2% from the pivot | no | vs market, base length, shakeout, upper half, above 10wk, breakout volume |
| Cup with handle | 2026-02-05 | Breakout on 2026-05-07 over the pivot ₹412.70 on volume +5380.5% vs normal; last close ₹426.85, +3.4% from the pivot | no | clear uptrend, prior uptrend, rounded |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
