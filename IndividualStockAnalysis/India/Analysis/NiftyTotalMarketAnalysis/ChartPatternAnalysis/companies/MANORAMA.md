# MANORAMA — Manorama Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹2,161.00 is 20.7% above the last close ₹1,790.90.** Does not qualify — fails flat length, flat depth, consolidation, rs in base, rs recovery.

![weekly chart with the general market](../charts/MANORAMA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +34.3%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-07-01 (4.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.68x the average day of the 10 weeks before them — lighter — week by week 0.60x → 0.73x → 0.75x (rising), while the price went -4.4%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (164,265 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 98,805 | 0.60x | -0.5% |
| 2026-12-04 | 5 | 119,148 | 0.73x | -3.3% |
| 2026-12-08 (in progress) | 2 | 122,794 | 0.75x | -0.6% |
| **The 3 weeks** | 11 | 112,414 | **0.68x** | **-4.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,790.90 | ₹2,161.00 | ₹1,060.60 | 17.1% | ₹1,881.90 | ₹1,757.01 | 155,440 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,161.00 | 2026-11-12 | ₹2,161.00 |
| low −19% | 2026-12-07 | ₹1,746.00 |
| Pivot | 2026-11-12 | ₹2,161.00 |
| Last close | 2026-12-08 | ₹1,790.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 103.8% from ₹1,060.60 (2026-01-22) to ₹2,161.00 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 12.1%, 6.8%, 3.6%, 8.7%, 5.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 40.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 19.2% from the base's high ₹2,161.00 to its low ₹1,746.00 (2026-12-07) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +31.6% from the cup with handle pivot ₹1,641.70 (breakout 2026-07-27) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.2% down from the top, 0.8 months from the start (2026-11-12) to the low (2026-12-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-12 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 91 (first third = 100); -11.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.1% over 9 weeks (2026-10-09 → 2026-12-08) and has improved for 0 weeks since; still 21.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +18.5%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-17 | Breakout on 2026-09-08 over the pivot ₹2,043.00 on volume +16.0% vs normal; last close ₹1,790.90, -12.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, breakout volume, consolidation |
| Double bottom | 2026-08-17 | Breakout on 2026-09-04 over the pivot ₹1,988.70 on volume +1.3% vs normal; last close ₹1,790.90, -9.9% from the pivot | no | vs market, base length, second bottom, breakout volume, consolidation |
| Cup with handle | 2026-05-05 | Breakout on 2026-08-14 over the pivot ₹1,706.90 on volume +4493.8% vs normal; last close ₹1,790.90, +4.9% from the pivot | no | clear uptrend, vs market, rounded, shakeout |
| Base on top of base | 2026-07-27 | Breakout on 2026-08-14 over the pivot ₹1,706.90 on volume +4493.8% vs normal; last close ₹1,790.90, +4.9% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Cup with handle | 2026-07-01 | Breakout on 2026-07-27 over the pivot ₹1,641.70 on volume +71.3% vs normal; last close ₹1,790.90, +9.1% from the pivot | no | depth, vs market, rounded, base length, upper half, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
