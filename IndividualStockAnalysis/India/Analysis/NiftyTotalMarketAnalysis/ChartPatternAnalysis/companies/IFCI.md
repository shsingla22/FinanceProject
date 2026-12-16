# IFCI — IFCI Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 24 sessions; pivot ₹64.70 is 21.9% above the last close ₹53.06.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/IFCI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +9.7%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-04-26 (31.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.42x the average day of the 10 weeks before them — lighter — week by week 0.29x → 0.64x → 0.20x (mixed), while the price went -9.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (32,204,033 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 9,380,752 | 0.29x | -5.7% |
| 2026-12-11 | 5 | 20,556,804 | 0.64x | -0.8% |
| 2026-12-15 (in progress) | 2 | 6,440,151 | 0.20x | -3.1% |
| **The 3 weeks** | 12 | 13,547,340 | **0.42x** | **-9.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹53.06 | ₹107.50 | ₹46.23 | 50.6% | ₹58.64 | ₹71.41 | 24,110,281 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹64.70 | 2026-11-11 | ₹64.70 |
| low −18% | 2026-12-15 | ₹52.91 |
| Pivot | 2026-11-11 | ₹64.70 |
| Last close | 2026-12-15 | ₹53.06 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 39.8% under the year's high ₹107.50 (2026-09-04) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 40.0% from ₹46.23 (2025-12-18) to ₹64.70 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 6.3%; the stock's usual weekly range 10.6%); ranges 6.3%, 6.9%, 6.6%, 8.7%, 9.4%, 5.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 23.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 18.2% from the base's high ₹64.70 to its low ₹52.91 (2026-12-15) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -16.9% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -2.3% from the double bottom pivot ₹66.25 (breakout 2026-05-27) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.2% down from the top, 1.1 months from the start (2026-11-11) to the low (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-11-11 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 87 (first third = 100); -16.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 49.7% over 15 weeks (2026-09-04 → 2026-12-15) and has improved for 0 weeks since; still 49.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -40.8%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -16.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-05-29 | Breakout on 2026-05-27 over the pivot ₹66.25 on volume +279.8% vs normal; last close ₹53.06, -19.9% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length |
| Flat base | 2026-04-20 | Breakout on 2026-05-27 over the pivot ₹66.25 on volume +279.8% vs normal; last close ₹53.06, -19.9% from the pivot — since fallen below the base's last low | no | clear uptrend |
| Base on top of base | 2026-01-16 | Breakout on 2026-02-09 over the pivot ₹63.48 on volume +587.2% vs normal; last close ₹53.06, -16.4% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, second length, consolidation, rs recovery |
| Double bottom | 2025-07-14 | Breakout on 2026-01-19 over the pivot ₹60.69 on volume +442.2% vs normal; last close ₹53.06, -12.6% from the pivot | no | clear uptrend, vs market, three bottoms, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-10-31 | Breakout on 2026-01-12 over the pivot ₹55.10 on volume +3947.4% vs normal; last close ₹53.06, -3.7% from the pivot | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
