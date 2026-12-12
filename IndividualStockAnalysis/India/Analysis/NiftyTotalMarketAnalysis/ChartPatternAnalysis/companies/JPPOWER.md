# JPPOWER — Jaiprakash Power Ventures Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹14.61 is 13.0% above the last close ₹12.93.** Does not qualify — fails clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JPPOWER.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -32.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-04-18 (21.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.38x the average day of the 10 weeks before them — lighter — week by week 0.40x → 0.36x → 0.37x (mixed), while the price went -3.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (61,030,170 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 24,487,645 | 0.40x | -1.7% |
| 2026-12-04 | 5 | 22,020,656 | 0.36x | -0.4% |
| 2026-12-08 (in progress) | 2 | 22,364,482 | 0.37x | -1.2% |
| **The 3 weeks** | 11 | 22,980,257 | **0.38x** | **-3.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹12.93 | ₹24.50 | ₹12.50 | 47.2% | ₹13.55 | ₹16.14 | 42,780,136 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹14.61 | 2026-11-12 | ₹14.61 |
| low −12% | 2026-12-08 | ₹12.90 |
| Pivot | 2026-11-12 | ₹14.61 |
| Last close | 2026-12-08 | ₹12.93 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 40.4% under the year's high ₹24.50 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.9% from ₹12.50 (2026-10-26) to ₹14.61 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 5 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 6.0%, 6.9%, 4.0%, 3.3%, 2.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 42.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 11.7% from the base's high ₹14.61 to its low ₹12.90 (2026-12-08) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -28.3% from the cup with handle pivot ₹20.38 (breakout 2026-05-27) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.7% down from the top, 0.9 months from the start (2026-11-12) to the low (2026-12-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-12 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 93 (first third = 100); -10.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 44.8% over 28 weeks (2026-05-29 → 2026-12-08) and has improved for 0 weeks since; still 44.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -30.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2025-11-20 | Breakout on 2026-05-27 over the pivot ₹21.05 on volume +794.7% vs normal; last close ₹12.93, -38.6% from the pivot — since fallen below the base's last low (another base of the same kind, from 2026-04-29, broke out the same day) | no | clear uptrend, vs market, shakeout, upper half, handle drop, rs recovery, rs outperform |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-27 over the pivot ₹21.05 on volume +794.7% vs normal; last close ₹12.93, -38.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-03-19 | Breakout on 2026-04-15 over the pivot ₹17.79 on volume +290.8% vs normal; last close ₹12.93, -27.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, on top, second length, consolidation, rs recovery |
| Flat base | 2026-02-04 | Breakout on 2026-03-19 over the pivot ₹16.18 on volume +1611.1% vs normal; last close ₹12.93, -20.1% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, sideways, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
