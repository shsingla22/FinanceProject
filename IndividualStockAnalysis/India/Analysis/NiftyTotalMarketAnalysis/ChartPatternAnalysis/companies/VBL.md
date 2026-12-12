# VBL — Varun Beverages Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 71 sessions; pivot ₹447.90 is 0.2% above the last close ₹446.90.** Does not qualify — fails clear uptrend, prior uptrend, rs recovery, rs outperform.

![weekly chart with the general market](../charts/VBL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -7.2%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-11-08 (10.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.86x the average day of the 10 weeks before them — about the same — week by week 0.84x → 0.83x → 0.99x (mixed), while the price went +4.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,326,543 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 4,472,070 | 0.84x | -0.6% |
| 2026-12-04 | 5 | 4,445,735 | 0.83x | +1.9% |
| 2026-12-08 (in progress) | 2 | 5,274,474 | 0.99x | +3.2% |
| **The 3 weeks** | 11 | 4,605,991 | **0.86x** | **+4.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹446.90 | ₹555.80 | ₹381.00 | 19.6% | ₹425.86 | ₹453.09 | 5,243,548 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹447.90 | 2026-08-26 | ₹447.90 |
| low −14% | 2026-10-23 | ₹385.80 |
| Pivot | 2026-08-26 | ₹447.90 |
| Last close | 2026-12-08 | ₹446.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.4% under the year's high ₹555.80 (2026-06-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.6% from ₹381.00 (2026-03-23) to ₹447.90 (2026-08-26) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.1%); ranges 10.8%, 3.3%, 5.8%, 4.0%, 4.6%, 4.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 74.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 71 sessions (14.2 weeks) from 2026-08-26 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 13.9% from the base's high ₹447.90 to its low ₹385.80 (2026-10-23) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +4.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.9% down from the top, 1.9 months from the start (2026-08-26) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 14.2 weeks, 2026-08-26 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-04, 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 98 (first third = 100); +4.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.4% over 15 weeks (2026-05-22 → 2026-09-04) and has improved for 14 weeks since; still 22.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -14.4%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-15 | Breakout on 2026-12-08 over the pivot ₹443.40 on volume +20.8% vs normal; last close ₹446.90, +0.8% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-04-27 | Breakout on 2026-05-22 over the pivot ₹534.70 on volume +169.2% vs normal; last close ₹446.90, -16.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation |
| Flat base | 2026-02-18 | Breakout on 2026-04-17 over the pivot ₹466.00 on volume +108.7% vs normal; last close ₹446.90, -4.1% from the pivot | no | clear uptrend, prior uptrend, flat depth, sideways, rs recovery |
| Base on top of base | 2025-11-28 | Breakout on 2026-01-06 over the pivot ₹496.95 on volume +32.6% vs normal; last close ₹446.90, -10.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, market new lows, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
