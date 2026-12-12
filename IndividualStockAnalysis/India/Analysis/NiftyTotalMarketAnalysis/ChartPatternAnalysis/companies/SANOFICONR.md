# SANOFICONR — Sanofi Consumer Healthcare India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 28 sessions; pivot ₹3,771.90 is 5.6% above the last close ₹3,570.80.** Does not qualify — fails clear uptrend, prior uptrend, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SANOFICONR.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -22.7%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-09-13 (2.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.44x the average day of the 10 weeks before them — heavier — week by week 2.89x → 0.76x → 0.21x (falling), while the price went +3.7%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (23,441 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 67,766 | 2.89x | +1.9% |
| 2026-12-04 | 5 | 17,845 | 0.76x | +4.0% |
| 2026-12-08 (in progress) | 2 | 4,952 | 0.21x | -2.2% |
| **The 3 weeks** | 11 | 33,654 | **1.44x** | **+3.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,570.80 | ₹5,255.00 | ₹3,168.20 | 32.0% | ₹3,505.77 | ₹4,120.83 | 28,728 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹3,771.90 | 2026-10-29 | ₹3,771.90 |
| low −12% | 2026-10-30 | ₹3,313.20 |
| Pivot | 2026-10-29 | ₹3,771.90 |
| Last close | 2026-12-08 | ₹3,570.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.2% under the year's high ₹5,255.00 (2026-05-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.1% from ₹3,168.20 (2026-10-26) to ₹3,771.90 (2026-10-29) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 5.3%, 6.9%, 6.0%, 5.8%, 10.4%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 24.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-27); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 28 sessions (5.6 weeks) from 2026-10-29 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 12.2% from the base's high ₹3,771.90 to its low ₹3,313.20 (2026-10-30) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +3.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -23.9% from the cup with handle pivot ₹4,955.60 (breakout 2026-05-14) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.2% down from the top, 0.0 months from the start (2026-10-29) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-10-29 to 2026-12-08 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 98 (first third = 100); -6.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.6% over 33 weeks (2026-04-02 → 2026-11-20) and has improved for 3 weeks since; still 32.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -24.3%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-29 | Breakout on 2026-12-03 over the pivot ₹3,643.50 on volume -39.9% vs normal; last close ₹3,570.80, -2.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume, rs in base, rs recovery, rs outperform |
| Cup with handle | 2025-11-14 | Breakout on 2026-05-14 over the pivot ₹4,955.60 on volume -4.4% vs normal; last close ₹3,570.80, -27.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, breakout volume, rs recovery |
| Double bottom | 2025-08-05 | Breakout on 2026-05-14 over the pivot ₹4,955.60 on volume -4.4% vs normal; last close ₹3,570.80, -27.9% from the pivot — since fallen below the base's last low | no | vs market, base length, upper half, breakout volume, rs recovery |
| Base on top of base | 2026-02-26 | Breakout on 2026-05-14 over the pivot ₹4,955.60 on volume -4.4% vs normal; last close ₹3,570.80, -27.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume, rs recovery |
| Double bottom | 2026-02-03 | Breakout on 2026-02-26 over the pivot ₹4,399.90 on volume +26046.0% vs normal; last close ₹3,570.80, -18.8% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-02-03 | Breakout on 2026-02-26 over the pivot ₹4,433.90 on volume +26046.0% vs normal; last close ₹3,570.80, -19.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
