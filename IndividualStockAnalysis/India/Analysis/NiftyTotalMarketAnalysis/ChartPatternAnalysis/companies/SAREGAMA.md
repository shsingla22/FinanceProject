# SAREGAMA — Saregama India Ltd

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 24 sessions; pivot ₹693.40 is 17.9% above the last close ₹588.35.** Does not qualify — fails market new lows, rs in base.

![weekly chart with the general market](../charts/SAREGAMA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +53.7%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1997-07-30 (29.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.46x the average day of the 10 weeks before them — lighter — week by week 0.60x → 0.36x → 0.41x (mixed), while the price went -11.8%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,272,412 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 769,118 | 0.60x | -7.3% |
| 2026-12-04 | 5 | 461,319 | 0.36x | -0.4% |
| 2026-12-08 (in progress) | 2 | 517,561 | 0.41x | -4.4% |
| **The 3 weeks** | 11 | 583,472 | **0.46x** | **-11.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹588.35 | ₹693.40 | ₹307.05 | 15.2% | ₹580.12 | ₹517.37 | 1,268,380 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-04 | ₹636.80 |
| top +14% | 2026-11-04 | ₹652.90 |
| 2nd base low | 2026-12-08 | ₹584.95 |
| Pivot | 2026-11-18 | ₹693.40 |
| Last close | 2026-12-08 | ₹588.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-05): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-05): up 87.1% from ₹307.05 (2026-03-09) to ₹574.50 (2026-08-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 20.4%, 5.9%, 5.4%, 10.5%, 5.1%, 6.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 11.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-04 over ₹574.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.6% over that pivot, to ₹652.90 on 2026-11-04 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹584.95 is 1.8% above the first base's pivot ₹574.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 24 sessions (4.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.4% down from the top, 1.1 months from the start (2026-11-04) to the low (2026-12-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-11-04 to 2026-12-08 — a square box (4–7 weeks, 10.4% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 91 (first third = 100); -10.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 12.5% under its 52-week high (2026-11-20) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +28.8%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-05 | Breakout on 2026-11-04 over the pivot ₹574.50 on volume +5470.9% vs normal; last close ₹588.35, +2.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Ascending base | 2026-06-01 | Breakout on 2026-07-28 over the pivot ₹519.80 on volume -61.5% vs normal; last close ₹588.35, +13.2% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, breakout volume |
| Saucer with handle | 2025-09-18 | Breakout on 2026-07-20 over the pivot ₹509.90 on volume -47.6% vs normal; last close ₹588.35, +15.4% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, vs market, breakout volume |
| Flat base | 2026-06-29 | Breakout on 2026-07-20 over the pivot ₹509.90 on volume -47.6% vs normal; last close ₹588.35, +15.4% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation |
| Base on top of base | 2026-05-15 | Breakout on 2026-06-01 over the pivot ₹443.00 on volume +377.5% vs normal; last close ₹588.35, +32.8% from the pivot (the same base also meets the ascending base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Flat base | 2026-02-11 | Breakout on 2026-05-14 over the pivot ₹375.00 on volume +9038.3% vs normal; last close ₹588.35, +56.9% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
