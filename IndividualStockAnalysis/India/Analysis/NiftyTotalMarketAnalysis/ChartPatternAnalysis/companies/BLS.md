# BLS — BLS International Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 37 sessions; pivot ₹244.62 is 4.6% above the last close ₹233.81.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BLS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -27.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-06-14 (10.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.04x the average day of the 10 weeks before them — about the same — week by week 0.35x → 1.78x → 0.58x (mixed), while the price went +5.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,125,109 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 397,845 | 0.35x | -2.7% |
| 2026-12-04 | 5 | 2,000,965 | 1.78x | +7.5% |
| 2026-12-08 (in progress) | 2 | 648,881 | 0.58x | +0.3% |
| **The 3 weeks** | 11 | 1,172,179 | **1.04x** | **+5.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹233.81 | ₹340.40 | ₹203.15 | 31.3% | ₹222.24 | ₹239.36 | 1,147,850 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −17% | 2026-10-23 | ₹203.15 |
| base high ₹244.62 | 2026-12-04 | ₹244.62 |
| Pivot | 2026-12-04 | ₹244.62 |
| Last close | 2026-12-08 | ₹233.81 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 33.1% under the year's high ₹359.00 (2025-10-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.2% from ₹212.00 (2026-10-01) to ₹240.00 (2026-10-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 9.3%, 5.7%, 4.5%, 5.3%, 12.0%, 2.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 57.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 37 sessions (7.4 weeks) from 2026-10-15 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.0% from the base's high ₹244.62 to its low ₹203.15 (2026-10-23) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +4.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -13.3% from the double bottom pivot ₹276.80 (breakout 2026-08-14) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.4% down from the top, 0.3 months from the start (2026-10-15) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.4 weeks, 2026-10-15 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 96 (first third = 100); -5.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.1% over 49 weeks (2025-12-19 → 2026-11-27) and has improved for 2 weeks since; still 29.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -10.8%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-15 | Breakout on 2026-12-04 over the pivot ₹232.93 on volume +605.0% vs normal; last close ₹233.81, +0.4% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-04-16 | Breakout on 2026-08-14 over the pivot ₹276.80 on volume +111.7% vs normal; last close ₹233.81, -15.5% from the pivot | no | clear uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Flat base | 2026-06-22 | Breakout on 2026-08-14 over the pivot ₹276.80 on volume +111.7% vs normal; last close ₹233.81, -15.5% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Cup with handle | 2025-11-13 | Breakout on 2025-12-19 over the pivot ₹324.25 on volume +143.6% vs normal; last close ₹233.81, -27.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2025-11-13 | Breakout on 2025-12-19 over the pivot ₹324.25 on volume +143.6% vs normal; last close ₹233.81, -27.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
