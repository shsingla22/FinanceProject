# ENTERO — Entero Healthcare Solutions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹2,137.60 is 20.9% above the last close ₹1,768.70.** Does not qualify — fails flat length, flat depth, sideways, consolidation, rs in base, rs recovery.

![weekly chart with the general market](../charts/ENTERO.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +71.1%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-02-16 (2.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.69x the average day of the 10 weeks before them — lighter — week by week 0.98x → 0.57x → 0.59x (mixed), while the price went -7.0%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (242,896 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 239,013 | 0.98x | -4.1% |
| 2026-12-04 | 5 | 137,485 | 0.57x | -3.0% |
| 2026-12-11 | 5 | 143,828 | 0.59x | +0.0% |
| **The 3 weeks** | 14 | 168,758 | **0.69x** | **-7.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,768.70 | ₹2,137.60 | ₹944.00 | 17.3% | ₹1,756.14 | ₹1,515.74 | 200,879 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,137.60 | 2026-11-09 | ₹2,137.60 |
| low −19% | 2026-12-09 | ₹1,733.40 |
| Pivot | 2026-11-09 | ₹2,137.60 |
| Last close | 2026-12-11 | ₹1,768.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 126.4% from ₹944.00 (2025-12-29) to ₹2,137.60 (2026-11-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 5.1%; the stock's usual weekly range 8.5%); ranges 9.5%, 7.2%, 9.1%, 6.4%, 8.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 82.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-09 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 18.9% from the base's high ₹2,137.60 to its low ₹1,733.40 (2026-12-09) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -16.4% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +70.6% from the cup with handle pivot ₹1,253.30 (breakout 2026-07-27) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.9% down from the top, 1.0 months from the start (2026-11-09) to the low (2026-12-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-09 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 90 (first third = 100); -12.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 15.3% over 5 weeks (2026-11-08 → 2026-12-11) and has improved for 0 weeks since; still 15.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +58.4%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-05-26 | Breakout on 2026-08-24 over the pivot ₹1,467.80 on volume +1537.0% vs normal; last close ₹1,768.70, +20.5% from the pivot | no | clear uptrend, saucer shallow, vs market |
| Base on top of base | 2026-07-27 | Breakout on 2026-08-10 over the pivot ₹1,293.30 on volume +1274.3% vs normal; last close ₹1,768.70, +36.8% from the pivot | no | second length, market new lows, consolidation |
| Cup with handle | 2026-05-25 | Breakout on 2026-07-27 over the pivot ₹1,253.30 on volume +14.2% vs normal; last close ₹1,768.70, +41.1% from the pivot | no | vs market, base length, upper half, above 10wk, breakout volume |
| Flat base | 2026-04-17 | Breakout on 2026-05-22 over the pivot ₹1,318.60 on volume +175.2% vs normal; last close ₹1,768.70, +34.1% from the pivot | no | clear uptrend, flat length |
| Double bottom | 2026-04-17 | Breakout on 2026-05-21 over the pivot ₹1,284.00 on volume +544.2% vs normal; last close ₹1,768.70, +37.7% from the pivot | no | clear uptrend, vs market, base length |
| Flat base | 2025-10-09 | Breakout on 2026-01-12 over the pivot ₹1,224.60 on volume -0.1% vs normal; last close ₹1,768.70, +44.4% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
