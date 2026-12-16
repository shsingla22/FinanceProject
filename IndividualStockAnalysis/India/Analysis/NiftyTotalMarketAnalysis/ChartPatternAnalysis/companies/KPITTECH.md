# KPITTECH — KPIT Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-09 over the pivot ₹571.40 on volume +385.6% vs normal; last close ₹551.45, -3.5% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, rs recovery, rs outperform.

**§11:** -3.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/KPITTECH.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -54.3%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-04-22 (7.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.43x the average day of the 10 weeks before them — heavier — week by week 0.38x → 2.75x → 0.77x (mixed), while the price went +6.0%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,081,383 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 793,970 | 0.38x | -1.7% |
| 2026-12-11 | 5 | 5,721,268 | 2.75x | +9.2% |
| 2026-12-15 (in progress) | 2 | 1,601,228 | 0.77x | -1.3% |
| **The 3 weeks** | 12 | 2,981,554 | **1.43x** | **+6.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹551.45 | ₹1,242.70 | ₹470.10 | 55.6% | ₹537.42 | ₹587.53 | 2,329,253 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹571.40 | 2026-10-28 | ₹571.40 |
| low −11% | 2026-12-04 | ₹506.00 |
| Pivot | 2026-10-28 | ₹571.40 |
| Breakout | 2026-12-09 | ₹588.00 |
| Last close | 2026-12-15 | ₹551.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 55.5% under the year's high ₹1,284.90 (2025-12-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.5% from ₹470.10 (2026-10-08) to ₹571.40 (2026-10-28) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 7.3%, 5.5%, 8.3%, 4.4%, 4.7%, 15.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 38.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-11); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 29 sessions (5.8 weeks) from 2026-10-28 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 11.4% from the base's high ₹571.40 to its low ₹506.00 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +385.6% against the 50-day average on 2026-12-09 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹588.00, +2.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.4% down from the top, 1.2 months from the start (2026-10-28) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.8 weeks, 2026-10-28 to 2026-12-08 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30, 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 94 (first third = 100); -5.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 58.9% over 50 weeks (2025-12-19 → 2026-12-04) and has improved for 1 weeks since; still 55.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -26.4%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-28 | Breakout on 2026-12-07 over the pivot ₹538.80 on volume +429.2% vs normal; last close ₹551.45, +2.3% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Flat base | 2026-05-06 | Breakout on 2026-06-02 over the pivot ₹805.85 on volume +66.3% vs normal; last close ₹551.45, -31.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
