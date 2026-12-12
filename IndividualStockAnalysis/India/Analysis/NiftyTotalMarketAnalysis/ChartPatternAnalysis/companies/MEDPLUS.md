# MEDPLUS — Medplus Health Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 73 sessions; pivot ₹695.00 is 6.0% above the last close ₹655.70.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/MEDPLUS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -19.1%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-12-23 (5.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.94x the average day of the 10 weeks before them — heavier — week by week 2.46x → 0.82x → 2.66x (mixed), while the price went +8.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (173,173 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 425,322 | 2.46x | +1.6% |
| 2026-12-04 | 5 | 141,647 | 0.82x | -1.6% |
| 2026-12-11 | 5 | 460,232 | 2.66x | +8.6% |
| **The 3 weeks** | 14 | 336,477 | **1.94x** | **+8.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹655.70 | ₹1,022.20 | ₹565.60 | 35.9% | ₹612.07 | ₹708.33 | 236,552 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹695.00 | 2026-08-27 | ₹695.00 |
| low −19% | 2026-10-30 | ₹565.60 |
| Pivot | 2026-08-27 | ₹695.00 |
| Last close | 2026-12-11 | ₹655.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.0% under the year's high ₹1,022.20 (2026-05-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 7.3% from ₹648.00 (2026-08-19) to ₹695.00 (2026-08-27) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 4.6%, 6.5%, 7.8%, 3.9%, 4.3%, 10.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 49.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27, 2026-12-11); 2 such down week(s) (2026-10-30, 2026-11-20) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 73 sessions (14.6 weeks) from 2026-08-27 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 18.6% from the base's high ₹695.00 to its low ₹565.60 (2026-10-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -11.5% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -19.1% from the double bottom pivot ₹858.90 (breakout 2026-04-08) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.6% down from the top, 2.1 months from the start (2026-08-27) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 14.6 weeks, 2026-08-27 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-20); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 89 (first third = 100); -5.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 40.6% over 27 weeks (2026-05-15 → 2026-11-20) and has improved for 3 weeks since; still 35.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -25.1%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-23 | Breakout on 2026-05-15 over the pivot ₹916.00 on volume +250.9% vs normal; last close ₹655.70, -28.4% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, consolidation |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-23 over the pivot ₹905.00 on volume -47.6% vs normal; last close ₹655.70, -27.5% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) (another base of the same kind, from 2026-04-08, broke out the same day) | no | clear uptrend, breakout volume |
| Double bottom | 2026-02-10 | Breakout on 2026-04-08 over the pivot ₹858.90 on volume +89.5% vs normal; last close ₹655.70, -23.7% from the pivot | no | clear uptrend, base length |
| Base on top of base | 2025-11-03 | Breakout on 2026-02-04 over the pivot ₹870.00 on volume +64.4% vs normal; last close ₹655.70, -24.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, rs recovery, rs outperform |
| Double bottom | 2025-11-03 | Breakout on 2026-02-03 over the pivot ₹854.90 on volume +75.0% vs normal; last close ₹655.70, -23.3% from the pivot | no | clear uptrend, vs market, second bottom, rs recovery, rs outperform |
| Base on top of base | 2026-01-05 | Breakout on 2026-02-03 over the pivot ₹854.90 on volume +75.0% vs normal; last close ₹655.70, -23.3% from the pivot — since fallen below the base's last low | no | clear uptrend, rs recovery, rs outperform |
| Cup with handle | 2025-11-03 | Breakout on 2026-01-05 over the pivot ₹829.90 on volume -76.6% vs normal; last close ₹655.70, -21.0% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Double bottom | 2025-07-17 | Breakout on 2026-01-05 over the pivot ₹829.90 on volume -76.6% vs normal; last close ₹655.70, -21.0% from the pivot — since fallen below the base's last low | no | vs market, second bottom, upper half, above 10wk, breakout volume, heavy selling, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
