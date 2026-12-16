# NAZARA — Nazara Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 21 sessions; pivot ₹435.25 is 16.4% above the last close ₹373.85.** Does not qualify — fails flat length, sideways, rs in base, rs recovery.

![weekly chart with the general market](../charts/NAZARA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +65.6%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-03-30 (5.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.39x the average day of the 10 weeks before them — lighter — week by week 0.35x → 0.49x → 0.23x (mixed), while the price went -0.9%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,582,015 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 549,982 | 0.35x | +3.0% |
| 2026-12-11 | 5 | 781,454 | 0.49x | -2.0% |
| 2026-12-15 (in progress) | 2 | 361,215 | 0.23x | -1.8% |
| **The 3 weeks** | 12 | 614,968 | **0.39x** | **-0.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹373.85 | ₹435.25 | ₹215.70 | 14.1% | ₹398.44 | ₹355.25 | 1,314,913 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹435.25 | 2026-11-16 | ₹435.25 |
| low −14% | 2026-11-25 | ₹372.55 |
| Pivot | 2026-11-16 | ₹435.25 |
| Last close | 2026-12-15 | ₹373.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 101.8% from ₹215.70 (2026-03-23) to ₹435.25 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 5.8%, 11.8%, 4.7%, 6.2%, 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 21.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.4% from the base's high ₹435.25 to its low ₹372.55 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -11.8% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +47.4% from the double bottom pivot ₹295.20 (breakout 2026-05-15) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.4% down from the top, 0.3 months from the start (2026-11-16) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-16 to 2026-12-15 — a square box (4–7 weeks, 14.4% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 94 (first third = 100); -10.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.7% over 9 weeks (2026-10-16 → 2026-12-15) and has improved for 0 weeks since; still 17.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +28.5%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-28 | Breakout on 2026-09-29 over the pivot ₹384.50 on volume +3.4% vs normal; last close ₹373.85, -2.8% from the pivot | no | breakout volume |
| Saucer with handle | 2025-08-13 | Breakout on 2026-08-28 over the pivot ₹365.00 on volume +223.1% vs normal; last close ₹373.85, +2.4% from the pivot | no | saucer shallow, rounded, vs market, no wedge, wide loose |
| Base on top of base | 2026-08-04 | Breakout on 2026-08-28 over the pivot ₹365.00 on volume +223.1% vs normal; last close ₹373.85, +2.4% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Cup with handle | 2026-05-15 | Breakout on 2026-07-31 over the pivot ₹315.00 on volume +865.8% vs normal; last close ₹373.85, +18.7% from the pivot | no | clear uptrend, vs market, rounded, base length |
| Base on top of base | 2026-05-15 | Breakout on 2026-07-31 over the pivot ₹315.00 on volume +865.8% vs normal; last close ₹373.85, +18.7% from the pivot (the same base also meets the flat base rules) | no | on top, market new lows |
| Double bottom | 2025-08-13 | Breakout on 2026-05-15 over the pivot ₹295.20 on volume +3093.7% vs normal; last close ₹373.85, +26.6% from the pivot | no | vs market, base length, middle, wide loose |
| Base on top of base | 2026-04-17 | Breakout on 2026-05-15 over the pivot ₹279.39 on volume +3093.7% vs normal; last close ₹373.85, +33.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation |
| Flat base | 2026-03-18 | Breakout on 2026-04-16 over the pivot ₹260.00 on volume +48.0% vs normal; last close ₹373.85, +43.8% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, consolidation, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
