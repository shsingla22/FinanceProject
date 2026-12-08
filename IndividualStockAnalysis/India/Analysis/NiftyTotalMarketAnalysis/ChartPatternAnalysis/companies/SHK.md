# SHK — S H KELKAR AND CO. LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 89 sessions; pivot ₹177.06 is 25.6% above the last close ₹140.97.** Does not qualify — fails clear uptrend, short advance, on top.

![weekly chart with the general market](../charts/SHK.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,187). It ranks 1,187 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -18.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹140.97 | ₹186.82 | ₹111.98 | 24.5% | ₹132.41 | ₹138.93 | 277,290 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-21 | ₹142.82 |
| top +26% | 2026-07-30 | ₹173.10 |
| 2nd base low | 2026-10-30 | ₹123.50 |
| Pivot | 2026-08-12 | ₹177.06 |
| Last close | 2026-12-07 | ₹140.97 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-17): the left peak is 47.1% under the year's high ₹275.50 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-17): up 30.2% from ₹111.98 (2026-03-30) to ₹145.84 (2026-06-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 9.4%, 4.9%, 4.0%, 3.8%, 11.1%, 3.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 27.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-24, 2026-07-31, 2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-07-21 over ₹137.80 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +25.6% over that pivot, to ₹173.10 on 2026-07-30 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹123.50 is 10.4% under the first base's pivot ₹137.80 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 89 sessions (17.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-16 | Breakout on 2026-07-27 over the pivot ₹145.84 on volume +66.7% vs normal; last close ₹140.97, -3.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2026-06-17 | Breakout on 2026-07-21 over the pivot ₹137.80 on volume +1037.5% vs normal; last close ₹140.97, +2.3% from the pivot | no | clear uptrend, vs market, base length |
| Cup with handle | 2026-05-07 | Breakout on 2026-06-16 over the pivot ₹139.90 on volume +125.9% vs normal; last close ₹140.97, +0.8% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| Double bottom | 2026-05-07 | Breakout on 2026-06-16 over the pivot ₹139.90 on volume +125.9% vs normal; last close ₹140.97, +0.8% from the pivot | no | clear uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
