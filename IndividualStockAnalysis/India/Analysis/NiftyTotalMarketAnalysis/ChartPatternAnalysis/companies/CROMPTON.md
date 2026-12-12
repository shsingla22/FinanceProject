# CROMPTON — Crompton Greaves Consumer Electricals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 35 sessions; pivot ₹226.31 is 16.4% above the last close ₹194.50.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/CROMPTON.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -25.5%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-05-13 (10.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.82x the average day of the 10 weeks before them — heavier — week by week 0.60x → 2.51x → 2.51x (mixed), while the price went -12.9%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (4,494,404 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,696,793 | 0.60x | -5.6% |
| 2026-12-04 | 5 | 11,284,936 | 2.51x | -9.0% |
| 2026-12-08 (in progress) | 2 | 11,269,951 | 2.51x | +1.3% |
| **The 3 weeks** | 11 | 8,159,250 | **1.82x** | **-12.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹194.50 | ₹310.50 | ₹189.30 | 37.4% | ₹205.64 | ₹236.67 | 5,681,372 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹226.31 | 2026-11-23 | ₹226.31 |
| low −16% | 2026-12-04 | ₹189.30 |
| Pivot | 2026-11-23 | ₹226.31 |
| Last close | 2026-12-08 | ₹194.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.6% under the year's high ₹310.50 (2026-05-15) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 10.3% from ₹201.10 (2026-10-01) to ₹221.73 (2026-10-19) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 12.8%, 5.9%, 8.4%, 7.6%, 14.3%, 7.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 86.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 35 sessions (7.0 weeks) from 2026-10-19 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.4% from the base's high ₹226.31 to its low ₹189.30 (2026-12-04) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +3.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -16.9% from the cup with handle pivot ₹266.94 (breakout 2026-04-28) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.6% down from the top, 1.5 months from the start (2026-10-19) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.0 weeks, 2026-10-19 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-04); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 89 (first third = 100); -12.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 40.5% over 29 weeks (2026-05-15 → 2026-12-04) and has improved for 1 weeks since; still 40.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -24.3%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-09-02 | Breakout on 2026-05-15 over the pivot ₹299.15 on volume +334.3% vs normal; last close ₹194.50, -35.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, saucer shallow, vs market, shakeout, rs recovery |
| Flat base | 2026-02-17 | Breakout on 2026-04-29 over the pivot ₹274.77 on volume +451.0% vs normal; last close ₹194.50, -29.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Cup with handle | 2026-02-17 | Breakout on 2026-04-28 over the pivot ₹266.94 on volume +268.6% vs normal; last close ₹194.50, -27.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, base length, upper half, rs recovery, rs outperform |
| Flat base | 2025-12-18 | Breakout on 2026-02-16 over the pivot ₹269.85 on volume +64.4% vs normal; last close ₹194.50, -27.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
