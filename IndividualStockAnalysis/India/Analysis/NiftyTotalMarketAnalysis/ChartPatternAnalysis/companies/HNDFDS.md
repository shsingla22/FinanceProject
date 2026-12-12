# HNDFDS — HINDUSTAN FOODS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹590.00 is 7.0% above the last close ₹551.20.** Does not qualify — fails clear uptrend, flat length, rs recovery, rs outperform.

![weekly chart with the general market](../charts/HNDFDS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 692). Its size segment is the Nifty Microcap 250. Over the last year: the stock +3.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-06-06 (3.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.77x the average day of the 10 weeks before them — about the same — week by week 0.73x → 0.95x → 0.39x (mixed), while the price went -0.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (74,438 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 54,338 | 0.73x | +0.0% |
| 2026-12-04 | 5 | 70,806 | 0.95x | +0.8% |
| 2026-12-08 (in progress) | 2 | 29,402 | 0.39x | -1.4% |
| **The 3 weeks** | 11 | 57,290 | **0.77x** | **-0.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹551.20 | ₹677.75 | ₹442.00 | 18.7% | ₹553.69 | ₹568.61 | 62,564 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −11% | 2026-11-18 | ₹527.00 |
| base high ₹590.00 | 2026-12-01 | ₹590.00 |
| Pivot | 2026-12-01 | ₹590.00 |
| Last close | 2026-12-08 | ₹551.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.1% under the year's high ₹677.75 (2026-08-19) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 33.3% from ₹442.00 (2026-01-30) to ₹589.00 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.6%); ranges 11.7%, 3.7%, 5.9%, 5.9%, 6.6%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 73.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.7% from the base's high ₹590.00 to its low ₹527.00 (2026-11-18) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +10.0% from the cup with handle pivot ₹535.30 (breakout 2026-05-06) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.5% down from the top, 0.4 months from the start (2026-11-05) to the low (2026-11-18) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-05 to 2026-12-08 — a square box (4–7 weeks, 10.5% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 100 (first third = 100); -2.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.2% over 16 weeks (2026-08-21 → 2026-12-08) and has improved for 0 weeks since; still 17.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +4.7%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-15 | Breakout on 2026-08-12 over the pivot ₹595.00 on volume +42.8% vs normal; last close ₹551.20, -7.4% from the pivot | no | clear uptrend, prior uptrend, market new lows |
| Base on top of base | 2026-05-06 | Breakout on 2026-06-15 over the pivot ₹553.45 on volume +144.2% vs normal; last close ₹551.20, -0.4% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2025-11-24 | Breakout on 2026-05-06 over the pivot ₹535.30 on volume +189.6% vs normal; last close ₹551.20, +3.0% from the pivot | no | clear uptrend, vs market, rounded, handle length, upper half, above 10wk, no wedge, handle drop, heavy selling, rs recovery |
| Flat base | 2026-02-12 | Breakout on 2026-05-06 over the pivot ₹535.30 on volume +189.6% vs normal; last close ₹551.20, +3.0% from the pivot | no | clear uptrend, prior uptrend, rs recovery |
| Base on top of base | 2026-04-15 | Breakout on 2026-05-06 over the pivot ₹533.00 on volume +189.6% vs normal; last close ₹551.20, +3.4% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Cup with handle | 2026-02-12 | Breakout on 2026-04-15 over the pivot ₹516.50 on volume +45.5% vs normal; last close ₹551.20, +6.7% from the pivot | no | clear uptrend, prior uptrend, base length, upper half, above 10wk, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
