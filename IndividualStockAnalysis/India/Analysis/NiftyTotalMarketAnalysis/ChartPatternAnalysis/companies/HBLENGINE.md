# HBLENGINE — HBL Engineering Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹865.00 is 17.7% above the last close ₹734.65.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/HBLENGINE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -13.2%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-01-04 (19.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.26x the average day of the 10 weeks before them — lighter — week by week 0.31x → 0.26x → 0.15x (falling), while the price went -3.4%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,598,523 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 798,701 | 0.31x | -0.4% |
| 2026-12-04 | 5 | 686,195 | 0.26x | -3.5% |
| 2026-12-08 (in progress) | 2 | 396,482 | 0.15x | +0.5% |
| **The 3 weeks** | 11 | 674,431 | **0.26x** | **-3.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹734.65 | ₹984.90 | ₹613.00 | 25.4% | ₹770.69 | ₹760.12 | 2,217,717 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹865.00 | 2026-11-05 | ₹865.00 |
| low −16% | 2026-11-30 | ₹726.35 |
| Pivot | 2026-11-05 | ₹865.00 |
| Last close | 2026-12-08 | ₹734.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 22.9% under the year's high ₹1,122.00 (2025-11-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.1% from ₹613.00 (2026-03-30) to ₹865.00 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.1%; the stock's usual weekly range 8.6%); ranges 11.3%, 5.6%, 8.0%, 4.3%, 6.2%, 1.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 19.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.0% from the base's high ₹865.00 to its low ₹726.35 (2026-11-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -13.4% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +4.2% from the cup with handle pivot ₹829.90 (breakout 2026-10-16) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.0% down from the top, 0.8 months from the start (2026-11-05) to the low (2026-11-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-05 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 89 (first third = 100); -11.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.4% over 34 weeks (2026-01-02 → 2026-08-28) and has improved for 15 weeks since; still 22.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -4.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -17.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-16 | Breakout on 2026-11-05 over the pivot ₹842.00 on volume -30.8% vs normal; last close ₹734.65, -12.7% from the pivot — since fallen below the base's last low | no | clear uptrend, on top, second length, market new lows, breakout volume, consolidation, rs recovery |
| Cup with handle | 2026-06-25 | Breakout on 2026-10-16 over the pivot ₹829.90 on volume +2154.0% vs normal; last close ₹734.65, -11.5% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Base on top of base | 2026-09-25 | Breakout on 2026-10-16 over the pivot ₹829.90 on volume +2154.0% vs normal; last close ₹734.65, -11.5% from the pivot | no | clear uptrend, on top, second length, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-08-05 | Breakout on 2026-09-25 over the pivot ₹786.40 on volume +240.3% vs normal; last close ₹734.65, -6.6% from the pivot | no | clear uptrend, flat depth, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
