# WONDERLA — WONDERLA HOLIDAYS LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 69 sessions; pivot ₹555.00 is 12.4% above the last close ₹493.60 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, on top.

![weekly chart with the general market](../charts/WONDERLA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 989). It ranks 989 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -12.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹493.60 | ₹574.45 | ₹447.05 | 14.1% | ₹495.12 | ₹494.43 | 71,521 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-27 | ₹542.25 |
| top +5% | 2026-08-27 | ₹547.00 |
| 2nd base low | 2026-11-03 | ₹447.05 |
| Pivot | 2026-08-28 | ₹555.00 |
| Last close | 2026-12-07 | ₹493.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-16): the left peak is 19.9% under the year's high ₹714.95 (2025-04-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-16): up 25.9% from ₹455.00 (2026-03-02) to ₹572.90 (2026-04-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.4%); ranges 9.7%, 8.5%, 5.6%, 7.0%, 4.5%, 3.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 40.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-28); 1 such down week(s) (2026-11-08) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-27 over ₹522.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.7% over that pivot, to ₹547.00 on 2026-08-27 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹447.05 is 14.4% under the first base's pivot ₹522.50 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 69 sessions (13.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-04-16 | Breakout on 2026-08-27 over the pivot ₹522.50 on volume +139.0% vs normal; last close ₹493.60, -5.5% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom |
| Flat base | 2026-08-04 | Breakout on 2026-08-27 over the pivot ₹532.70 on volume +139.0% vs normal; last close ₹493.60, -7.3% from the pivot | no | clear uptrend, prior uptrend, flat length |
| Flat base | 2026-03-11 | Breakout on 2026-04-15 over the pivot ₹551.60 on volume +45.1% vs normal; last close ₹493.60, -10.5% from the pivot | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
