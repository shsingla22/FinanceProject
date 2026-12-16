# LTM — LTM Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 87 sessions; pivot ₹4,850.00 is 8.3% above the last close ₹4,477.40.** Does not qualify — fails clear uptrend, flat depth, rs in base.

![weekly chart with the general market](../charts/LTM.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -28.3%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-07-21 (10.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.12x the average day of the 10 weeks before them — about the same — week by week 0.75x → 1.71x → 0.57x (mixed), while the price went +3.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (436,399 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 328,187 | 0.75x | -1.4% |
| 2026-12-11 | 5 | 747,000 | 1.71x | +4.1% |
| 2026-12-15 (in progress) | 2 | 250,083 | 0.57x | +1.0% |
| **The 3 weeks** | 12 | 489,675 | **1.12x** | **+3.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,477.40 | ₹6,429.50 | ₹3,528.00 | 30.4% | ₹4,299.77 | ₹4,221.69 | 433,020 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹4,850.00 | 2026-08-11 | ₹4,850.00 |
| low −19% | 2026-10-07 | ₹3,905.60 |
| Pivot | 2026-08-11 | ₹4,850.00 |
| Last close | 2026-12-15 | ₹4,477.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.6% under the year's high ₹6,429.50 (2026-01-19) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 37.5% from ₹3,528.00 (2026-06-30) to ₹4,850.00 (2026-08-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 4.0%, 7.8%, 5.5%, 5.5%, 7.6%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 73.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-11); 1 such down week(s) (2026-10-23) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 87 sessions (17.4 weeks) from 2026-08-11 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 19.5% from the base's high ₹4,850.00 to its low ₹3,905.60 (2026-10-07) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.5% down from the top, 1.9 months from the start (2026-08-11) to the low (2026-10-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.4 weeks, 2026-08-11 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-25, 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 94 (first third = 100); -7.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 40.0% over 24 weeks (2026-01-16 → 2026-07-03) and has improved for 24 weeks since; still 31.1% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +14.9%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-11 | Breakout on 2026-12-08 over the pivot ₹4,419.50 on volume +66.9% vs normal; last close ₹4,477.40, +1.3% from the pivot | no | clear uptrend, vs market, rs in base, rs recovery |
| Cup with handle | 2026-11-06 | Breakout on 2026-12-07 over the pivot ₹4,421.20 on volume +333.6% vs normal; last close ₹4,477.40, +1.3% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-11-06 | Breakout on 2026-12-07 over the pivot ₹4,421.20 on volume +333.6% vs normal; last close ₹4,477.40, +1.3% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, rs recovery, rs outperform |
| Base on top of base | 2025-12-05 | Breakout on 2026-01-19 over the pivot ₹6,380.00 on volume +89.9% vs normal; last close ₹4,477.40, -29.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
