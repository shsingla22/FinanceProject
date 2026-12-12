# SONATSOFTW — Sonata Software Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 19 sessions; pivot ₹264.50 is 15.6% above the last close ₹228.87.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SONATSOFTW.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -34.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1999-07-28 (27.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.62x the average day of the 10 weeks before them — lighter — week by week 0.41x → 0.65x → 0.97x (rising), while the price went -0.7%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,411,970 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 584,374 | 0.41x | +1.4% |
| 2026-12-04 | 5 | 916,920 | 0.65x | -5.1% |
| 2026-12-08 (in progress) | 2 | 1,366,652 | 0.97x | +3.1% |
| **The 3 weeks** | 11 | 877,764 | **0.62x** | **-0.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹228.87 | ₹374.80 | ₹207.15 | 38.9% | ₹235.07 | ₹269.27 | 1,252,593 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹264.50 | 2026-11-11 | ₹264.50 |
| low −17% | 2026-12-04 | ₹220.80 |
| Pivot | 2026-11-11 | ₹264.50 |
| Last close | 2026-12-08 | ₹228.87 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 34.0% under the year's high ₹400.50 (2025-11-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.7% from ₹207.15 (2026-03-30) to ₹264.50 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.1%; the stock's usual weekly range 8.4%); ranges 10.6%, 9.4%, 3.6%, 6.2%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 63.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.5% from the base's high ₹264.50 to its low ₹220.80 (2026-12-04) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -10.8% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -9.5% from the double bottom pivot ₹292.40 (breakout 2026-06-16) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.5% down from the top, 0.8 months from the start (2026-11-11) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-11 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 94 (first third = 100); -10.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 40.2% over 49 weeks (2025-12-26 → 2026-12-04) and has improved for 1 weeks since; still 38.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -12.3%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-16 | Breakout on 2026-08-03 over the pivot ₹329.50 on volume +80.2% vs normal; last close ₹228.87, -30.5% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, on top, market new lows, consolidation, rs recovery |
| Cup with handle | 2026-06-18 | Breakout on 2026-07-13 over the pivot ₹294.00 on volume +864.1% vs normal; last close ₹228.87, -22.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-05-08 | Breakout on 2026-06-16 over the pivot ₹292.40 on volume +1292.9% vs normal; last close ₹228.87, -21.7% from the pivot | no | clear uptrend, vs market, base length, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-05-08 | Breakout on 2026-06-16 over the pivot ₹307.90 on volume +1292.9% vs normal; last close ₹228.87, -25.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-16 | Breakout on 2026-05-08 over the pivot ₹291.40 on volume +2228.2% vs normal; last close ₹228.87, -21.5% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, consolidation, rs recovery, rs outperform |
| Cup with handle | 2025-11-13 | Breakout on 2026-01-07 over the pivot ₹370.85 on volume +337.2% vs normal; last close ₹228.87, -38.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk, rs outperform |
| Double bottom | 2025-11-13 | Breakout on 2026-01-07 over the pivot ₹370.85 on volume +337.2% vs normal; last close ₹228.87, -38.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
