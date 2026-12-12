# KMEW — KNOWLEDGE MARINE & EN W L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹773.40 is 9.2% above the last close ₹708.05.** Does not qualify — fails flat length, consolidation.

![weekly chart with the general market](../charts/KMEW.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 704). Its size segment is the Nifty Microcap 250. Over the last year: the stock +133.5%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-11-14 (2.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.46x the average day of the 10 weeks before them — lighter — week by week 0.43x → 0.45x → 0.48x (rising), while the price went -1.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (845,245 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 359,302 | 0.43x | -3.6% |
| 2026-12-04 | 5 | 382,585 | 0.45x | +5.0% |
| 2026-12-11 | 5 | 407,722 | 0.48x | -2.4% |
| **The 3 weeks** | 14 | 384,910 | **0.46x** | **-1.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹708.05 | ₹773.40 | ₹279.61 | 8.5% | ₹678.90 | ₹557.44 | 719,151 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹773.40 | 2026-11-17 | ₹773.40 |
| low −12% | 2026-11-26 | ₹679.90 |
| Pivot | 2026-11-17 | ₹773.40 |
| Last close | 2026-12-11 | ₹708.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 211.1% from ₹248.61 (2025-11-17) to ₹773.40 (2026-11-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 7.5%; the stock's usual weekly range 12.6%); ranges 10.2%, 10.0%, 7.0%, 8.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 62.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-17 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 12.1% from the base's high ₹773.40 to its low ₹679.90 (2026-11-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -0.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +74.2% from the double bottom pivot ₹444.00 (breakout 2026-06-22) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.1% down from the top, 0.3 months from the start (2026-11-17) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-17 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 100 (first third = 100); -1.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.8% under its 52-week high (2026-11-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +89.6%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-12 | Breakout on 2026-11-12 over the pivot ₹683.40 on volume +607.4% vs normal; last close ₹708.05, +3.6% from the pivot | no | market new lows, rs in base |
| Cup with handle | 2026-09-03 | Breakout on 2026-09-29 over the pivot ₹607.60 on volume +470.3% vs normal; last close ₹708.05, +16.5% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, consolidation |
| Double bottom | 2026-09-03 | Breakout on 2026-09-29 over the pivot ₹607.60 on volume +470.3% vs normal; last close ₹708.05, +16.5% from the pivot | no | depth, vs market, base length, consolidation |
| Flat base | 2026-07-29 | Breakout on 2026-08-28 over the pivot ₹599.98 on volume +20.0% vs normal; last close ₹708.05, +18.0% from the pivot | no | flat length, flat depth, sideways, breakout volume |
| Base on top of base | 2026-06-22 | Breakout on 2026-07-10 over the pivot ₹481.76 on volume +11.8% vs normal; last close ₹708.05, +47.0% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Double bottom | 2026-05-07 | Breakout on 2026-06-22 over the pivot ₹444.00 on volume +204.1% vs normal; last close ₹708.05, +59.5% from the pivot | no | vs market, base length, second bottom, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
