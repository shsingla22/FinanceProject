# AEQUS — Aequs Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹248.80 is 7.2% above the last close ₹232.09.** Does not qualify — fails clear uptrend, flat length, consolidation, rs in base, rs recovery.

![weekly chart with the general market](../charts/AEQUS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +53.4%, Nifty 500 +3.8%, Nifty Smallcap 250 +12.4%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-12-10 (1.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.69x the average day of the 10 weeks before them — lighter — week by week 0.51x → 0.98x → 0.32x (mixed), while the price went +3.6%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,504,203 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,813,229 | 0.51x | -0.6% |
| 2026-12-04 | 5 | 5,421,502 | 0.98x | +8.8% |
| 2026-12-08 (in progress) | 2 | 1,763,333 | 0.32x | -4.2% |
| **The 3 weeks** | 11 | 3,807,917 | **0.69x** | **+3.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹232.09 | ₹294.70 | ₹113.30 | 21.2% | ₹237.50 | ₹233.19 | 5,606,549 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹248.80 | 2026-11-13 | ₹248.80 |
| low −14% | 2026-11-25 | ₹214.74 |
| Pivot | 2026-11-13 | ₹248.80 |
| Last close | 2026-12-08 | ₹232.09 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.6% under the year's high ₹294.70 (2026-10-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 119.6% from ₹113.30 (2026-03-16) to ₹248.80 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 6.0%; the stock's usual weekly range 10.1%); ranges 10.8%, 9.9%, 6.4%, 12.2%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 83.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.7% from the base's high ₹248.80 to its low ₹214.74 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -8.3% from the double bottom pivot ₹271.21 (breakout 2026-09-29) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.7% down from the top, 0.4 months from the start (2026-11-13) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-13 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 98 (first third = 100); -6.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.1% over 8 weeks (2026-10-01 → 2026-11-27) and has improved for 2 weeks since; still 24.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +24.1%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-09 | Breakout on 2026-09-29 over the pivot ₹271.21 on volume +230.1% vs normal; last close ₹232.09, -14.4% from the pivot | no | vs market, base length |
| High tight flag | 2026-04-27 | Breakout on 2026-06-22 over the pivot ₹225.45 on volume +307.9% vs normal; last close ₹232.09, +2.9% from the pivot (the same base also meets the high tight flag rules) | no | pole gain, flag volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
