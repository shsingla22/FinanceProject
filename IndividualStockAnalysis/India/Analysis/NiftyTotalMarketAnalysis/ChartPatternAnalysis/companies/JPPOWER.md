# JPPOWER — Jaiprakash Power Ventures Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹14.61 is 21.4% above the last close ₹12.03.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JPPOWER.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -35.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-04-18 (21.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.46x the average day of the 10 weeks before them — lighter — week by week 0.37x → 0.48x → 0.60x (rising), while the price went -8.4%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (59,657,995 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 22,020,656 | 0.37x | -0.4% |
| 2026-12-11 | 5 | 28,874,856 | 0.48x | -4.4% |
| 2026-12-15 (in progress) | 2 | 35,849,251 | 0.60x | -3.9% |
| **The 3 weeks** | 12 | 27,181,338 | **0.46x** | **-8.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹12.03 | ₹24.50 | ₹12.00 | 50.9% | ₹13.26 | ₹15.90 | 42,536,342 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹14.61 | 2026-11-12 | ₹14.61 |
| low −18% | 2026-12-15 | ₹12.00 |
| Pivot | 2026-11-12 | ₹14.61 |
| Last close | 2026-12-15 | ₹12.03 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 40.4% under the year's high ₹24.50 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.9% from ₹12.50 (2026-10-26) to ₹14.61 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 6.0%, 6.9%, 4.0%, 3.3%, 5.9%, 6.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 62.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.9% from the base's high ₹14.61 to its low ₹12.00 (2026-12-15) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -11.6% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -28.3% from the cup with handle pivot ₹20.38 (breakout 2026-05-27) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.9% down from the top, 1.1 months from the start (2026-11-12) to the low (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-12 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 88 (first third = 100); -16.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 48.5% over 29 weeks (2026-05-29 → 2026-12-15) and has improved for 0 weeks since; still 48.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -34.9%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -16.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2025-11-20 | Breakout on 2026-05-27 over the pivot ₹21.05 on volume +794.7% vs normal; last close ₹12.03, -42.9% from the pivot — since fallen below the base's last low (another base of the same kind, from 2026-04-29, broke out the same day) | no | clear uptrend, vs market, shakeout, upper half, handle drop, rs recovery, rs outperform |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-27 over the pivot ₹21.05 on volume +794.7% vs normal; last close ₹12.03, -42.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-03-19 | Breakout on 2026-04-15 over the pivot ₹17.79 on volume +290.8% vs normal; last close ₹12.03, -32.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, on top, second length, consolidation, rs recovery |
| Flat base | 2026-02-04 | Breakout on 2026-03-19 over the pivot ₹16.18 on volume +1611.1% vs normal; last close ₹12.03, -25.6% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, sideways, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
