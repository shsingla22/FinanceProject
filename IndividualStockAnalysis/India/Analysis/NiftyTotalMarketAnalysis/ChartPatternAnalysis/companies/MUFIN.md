# MUFIN — MUFIN GREEN FINANCE LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 83 sessions; pivot ₹145.00 is 13.1% above the last close ₹128.24 (the same base also meets the base on top of base and flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/MUFIN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,074). It ranks 1,074 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +20.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹128.24 | ₹145.00 | ₹95.00 | 11.6% | ₹133.91 | ₹131.93 | 1,286,308 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-05 | ₹134.45 |
| top +4% | 2026-08-07 | ₹138.40 |
| 2nd base low | 2026-12-04 | ₹123.33 |
| Pivot | 2026-11-05 | ₹145.00 |
| Last close | 2026-12-07 | ₹128.24 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-02): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-02): up 97.1% from ₹70.00 (2025-06-24) to ₹138.00 (2026-07-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 8.9%, 4.6%, 3.5%, 4.2%, 9.8%, 3.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 28.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 2 such down week(s) (2026-10-23, 2026-12-04) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-05 over ₹133.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.7% over that pivot, to ₹138.40 on 2026-08-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹123.33 is 7.6% under the first base's pivot ₹133.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 83 sessions (16.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-21 | Breakout on 2026-10-13 over the pivot ₹136.23 on volume +59.0% vs normal; last close ₹128.24, -5.9% from the pivot | no | depth, base length, second bottom |
| Double bottom | 2026-07-02 | Breakout on 2026-08-05 over the pivot ₹133.50 on volume +33.8% vs normal; last close ₹128.24, -3.9% from the pivot | no | depth, vs market, base length, breakout volume |
| Base on top of base | 2026-05-26 | Breakout on 2026-06-17 over the pivot ₹128.18 on volume +27.4% vs normal; last close ₹128.24, +0.0% from the pivot (the same base also meets the ascending base rules) | no | second length, market new lows, breakout volume |
| Cup with handle | 2026-02-19 | Breakout on 2026-05-20 over the pivot ₹121.00 on volume +21.2% vs normal; last close ₹128.24, +6.0% from the pivot | no | shakeout, no wedge, breakout volume |
| Double bottom | 2025-11-04 | Breakout on 2026-05-20 over the pivot ₹121.00 on volume +21.2% vs normal; last close ₹128.24, +6.0% from the pivot | no | clear uptrend, base length, second bottom, shakeout, no wedge, breakout volume |
| Flat base | 2026-04-20 | Breakout on 2026-05-20 over the pivot ₹121.00 on volume +21.2% vs normal; last close ₹128.24, +6.0% from the pivot | no | flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
