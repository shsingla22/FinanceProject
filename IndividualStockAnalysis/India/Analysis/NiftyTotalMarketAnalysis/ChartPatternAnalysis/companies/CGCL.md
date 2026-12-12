# CGCL — Capri Global Capital Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 19 sessions; pivot ₹252.50 is 13.6% above the last close ₹222.35.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery.

![weekly chart with the general market](../charts/CGCL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +17.3%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-10-29 (16.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.16x the average day of the 10 weeks before them — about the same — week by week 1.26x → 1.13x → 1.03x (falling), while the price went -5.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,994,332 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 7,573,558 | 1.26x | -3.1% |
| 2026-12-04 | 5 | 6,773,590 | 1.13x | -5.5% |
| 2026-12-08 (in progress) | 2 | 6,164,282 | 1.03x | +3.3% |
| **The 3 weeks** | 11 | 6,953,704 | **1.16x** | **-5.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹222.35 | ₹287.45 | ₹151.10 | 22.7% | ₹234.53 | ₹235.18 | 6,565,215 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹252.50 | 2026-11-11 | ₹252.50 |
| low −16% | 2026-12-04 | ₹211.52 |
| Pivot | 2026-11-11 | ₹252.50 |
| Last close | 2026-12-08 | ₹222.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.2% under the year's high ₹287.45 (2026-09-07) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 67.1% from ₹151.10 (2026-03-04) to ₹252.50 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 5.3%, 6.0%, 6.1%, 8.6%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 41.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.2% from the base's high ₹252.50 to its low ₹211.52 (2026-12-04) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -14.5% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +21.2% from the cup with handle pivot ₹208.40 (breakout 2026-06-12) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.2% down from the top, 0.8 months from the start (2026-11-11) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-11 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 91 (first third = 100); -11.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.7% over 13 weeks (2026-09-04 → 2026-12-04) and has improved for 1 weeks since; still 23.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +11.9%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -12.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-04 | Second base forming for 64 sessions; pivot ₹287.45 is 29.3% above the last close ₹222.35 | no | on top, rs in base, rs recovery |
| Flat base | 2026-07-10 | Breakout on 2026-09-03 over the pivot ₹264.53 on volume +101.7% vs normal; last close ₹222.35, -15.9% from the pivot | no | flat depth |
| Double bottom | 2026-07-10 | Breakout on 2026-08-26 over the pivot ₹243.87 on volume +458.5% vs normal; last close ₹222.35, -8.8% from the pivot | no | vs market, base length, consolidation |
| Base on top of base | 2026-06-15 | Breakout on 2026-06-30 over the pivot ₹225.99 on volume +679.3% vs normal; last close ₹222.35, -1.6% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Cup with handle | 2026-05-06 | Breakout on 2026-06-12 over the pivot ₹208.40 on volume +54.4% vs normal; last close ₹222.35, +6.7% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, shakeout |
| Double bottom | 2025-03-27 | Breakout on 2026-06-12 over the pivot ₹208.40 on volume +54.4% vs normal; last close ₹222.35, +6.7% from the pivot | no | vs market, base length, shakeout |
| Flat base | 2026-05-06 | Breakout on 2026-06-12 over the pivot ₹208.40 on volume +54.4% vs normal; last close ₹222.35, +6.7% from the pivot | no | clear uptrend |
| Base on top of base | 2026-04-10 | Breakout on 2026-05-04 over the pivot ₹191.56 on volume +263.7% vs normal; last close ₹222.35, +16.1% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Flat base | 2026-02-09 | Breakout on 2026-04-10 over the pivot ₹180.90 on volume -33.9% vs normal; last close ₹222.35, +22.9% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
