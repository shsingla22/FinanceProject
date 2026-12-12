# PARKHOSPS — Park Medi World Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹267.40 is 13.3% above the last close ₹236.08.** Does not qualify — fails clear uptrend, flat length, rs recovery, rs outperform.

![weekly chart with the general market](../charts/PARKHOSPS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +59.6%, Nifty 500 +3.1%, Nifty Microcap 250 +13.5%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-12-17 (1.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.41x the average day of the 10 weeks before them — lighter — week by week 0.50x → 0.31x → 0.43x (mixed), while the price went -0.8%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (875,542 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 433,504 | 0.50x | -0.7% |
| 2026-12-04 | 5 | 271,607 | 0.31x | -2.5% |
| 2026-12-11 | 5 | 380,706 | 0.43x | +2.4% |
| **The 3 weeks** | 14 | 356,827 | **0.41x** | **-0.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹236.08 | ₹305.00 | ₹138.10 | 22.6% | ₹239.80 | ₹267.88 | 791,623 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹267.40 | 2026-11-09 | ₹267.40 |
| low −14% | 2026-12-04 | ₹228.70 |
| Pivot | 2026-11-09 | ₹267.40 |
| Last close | 2026-12-11 | ₹236.08 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.3% under the year's high ₹305.00 (2026-07-01) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 93.6% from ₹138.10 (2025-12-18) to ₹267.40 (2026-11-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 13.9%, 7.4%, 4.7%, 8.7%, 5.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 46.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-09 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.5% from the base's high ₹267.40 to its low ₹228.70 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -6.9% from the double bottom pivot ₹287.25 (breakout 2026-07-31) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.5% down from the top, 0.8 months from the start (2026-11-09) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-09 to 2026-12-11 — a square box (4–7 weeks, 14.5% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 94 (first third = 100); -9.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.8% over 27 weeks (2026-05-29 → 2026-12-04) and has improved for 1 weeks since; still 23.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -13.6%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-01 | Breakout on 2026-07-31 over the pivot ₹287.25 on volume +180.3% vs normal; last close ₹236.08, -17.8% from the pivot — since fallen below the base's last low | no | depth, vs market, base length, shakeout, upper half, above 10wk, rs in base |
| Base on top of base | 2026-05-11 | Breakout on 2026-05-25 over the pivot ₹266.80 on volume +199.0% vs normal; last close ₹236.08, -11.5% from the pivot — since fallen below the base's last low (the same base also meets the ascending base rules) | no | short advance, second length, market new lows, consolidation |
| Flat base | 2026-03-10 | Breakout on 2026-04-17 over the pivot ₹216.20 on volume +16.2% vs normal; last close ₹236.08, +9.2% from the pivot | no | flat length, flat depth, breakout volume |
| Ascending base | 2026-01-09 | Breakout on 2026-04-08 over the pivot ₹205.55 on volume +17.4% vs normal; last close ₹236.08, +14.9% from the pivot | no | three pullbacks, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
