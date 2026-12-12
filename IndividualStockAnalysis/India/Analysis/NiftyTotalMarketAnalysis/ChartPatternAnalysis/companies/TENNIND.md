# TENNIND — Tenneco Clean Air India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 26 sessions; pivot ₹503.40 is 1.6% above the last close ₹495.70.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TENNIND.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +1.1%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-11-19 (1.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.59x the average day of the 10 weeks before them — heavier — week by week 0.81x → 1.75x → 2.06x (rising), while the price went +9.0%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (964,213 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 777,736 | 0.81x | -1.2% |
| 2026-12-04 | 5 | 1,691,359 | 1.75x | +0.6% |
| 2026-12-11 | 5 | 1,990,270 | 2.06x | +9.6% |
| **The 3 weeks** | 14 | 1,537,078 | **1.59x** | **+9.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹495.70 | ₹657.00 | ₹419.10 | 24.6% | ₹453.98 | ₹521.51 | 1,145,904 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −17% | 2026-11-09 | ₹420.10 |
| base high ₹503.40 | 2026-12-10 | ₹503.40 |
| Pivot | 2026-12-10 | ₹503.40 |
| Last close | 2026-12-11 | ₹495.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.3% under the year's high ₹657.00 (2026-05-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.2% from ₹419.10 (2026-10-30) to ₹491.00 (2026-11-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 16.2%, 8.9%, 6.3%, 5.5%, 5.0%, 11.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 45.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-12-04, 2026-12-11); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 26 sessions (5.2 weeks) from 2026-11-05 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.5% from the base's high ₹503.40 to its low ₹420.10 (2026-11-09) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +8.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.4% down from the top, 0.1 months from the start (2026-11-05) to the low (2026-11-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.2 weeks, 2026-11-05 to 2026-12-11 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 105 (first third = 100); +9.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.7% over 26 weeks (2026-05-08 → 2026-11-08) and has improved for 5 weeks since; still 26.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -11.7%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-23 | Breakout on 2026-12-11 over the pivot ₹491.00 on volume -44.6% vs normal; last close ₹495.70, +1.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-11-05 | Breakout on 2026-11-30 over the pivot ₹460.00 on volume +3.8% vs normal; last close ₹495.70, +7.8% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation, rs recovery, rs outperform |
| Ascending base | 2026-03-19 | Breakout on 2026-05-06 over the pivot ₹644.00 on volume -4.9% vs normal; last close ₹495.70, -23.0% from the pivot — since fallen below the base's last low | no | prior uptrend, three pullbacks, market pullbacks, breakout volume |
| Cup with handle | 2026-02-26 | Breakout on 2026-04-08 over the pivot ₹564.75 on volume -15.9% vs normal; last close ₹495.70, -12.2% from the pivot — since fallen below the base's last low | no | rounded, base length, upper half, above 10wk, breakout volume, consolidation |
| Double bottom | 2026-02-26 | Breakout on 2026-04-08 over the pivot ₹564.75 on volume -15.9% vs normal; last close ₹495.70, -12.2% from the pivot | no | base length, breakout volume, consolidation |
| Ascending base | 2025-12-04 | Breakout on 2026-02-26 over the pivot ₹589.80 on volume -59.7% vs normal; last close ₹495.70, -16.0% from the pivot — since fallen below the base's last low | no | market pullbacks, breakout volume |
| Flat base | 2026-01-05 | Breakout on 2026-02-04 over the pivot ₹556.40 on volume -18.5% vs normal; last close ₹495.70, -10.9% from the pivot | no | flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
