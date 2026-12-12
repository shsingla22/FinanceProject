# DEEPAKNTR — Deepak Nitrite Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 37 sessions; pivot ₹1,667.80 is 2.5% above the last close ₹1,627.70.** Does not qualify — fails clear uptrend, rs recovery, rs outperform.

![weekly chart with the general market](../charts/DEEPAKNTR.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +6.8%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-09-29 (16.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.56x the average day of the 10 weeks before them — lighter — week by week 0.44x → 0.62x → 0.62x (mixed), while the price went +6.3%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (327,460 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 145,704 | 0.44x | +0.5% |
| 2026-12-04 | 5 | 204,245 | 0.62x | +3.7% |
| 2026-12-08 (in progress) | 2 | 201,390 | 0.62x | +2.0% |
| **The 3 weeks** | 11 | 182,439 | **0.56x** | **+6.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,627.70 | ₹1,897.90 | ₹1,280.00 | 14.2% | ₹1,562.70 | ₹1,629.45 | 308,265 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,667.80 | 2026-10-15 | ₹1,667.80 |
| low −15% | 2026-10-23 | ₹1,421.20 |
| Pivot | 2026-10-15 | ₹1,667.80 |
| Last close | 2026-12-08 | ₹1,627.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.1% under the year's high ₹1,897.90 (2026-05-12) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.3% from ₹1,280.00 (2026-03-30) to ₹1,667.80 (2026-10-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 6.1%, 6.0%, 5.5%, 5.2%, 6.0%, 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 37.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 37 sessions (7.4 weeks) from 2026-10-15 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 14.8% from the base's high ₹1,667.80 to its low ₹1,421.20 (2026-10-23) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +4.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -6.3% from the cup with handle pivot ₹1,780.00 (breakout 2026-05-06) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.8% down from the top, 0.3 months from the start (2026-10-15) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.4 weeks, 2026-10-15 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 95 (first third = 100); -6.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.7% over 28 weeks (2026-05-08 → 2026-11-20) and has improved for 3 weeks since; still 17.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -2.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Second base forming for 18 sessions; pivot ₹1,641.30 is 0.8% above the last close ₹1,627.70 | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-10-15 | Breakout on 2026-11-12 over the pivot ₹1,615.00 on volume -31.6% vs normal; last close ₹1,627.70, +0.8% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-08-05 | Breakout on 2026-11-12 over the pivot ₹1,615.00 on volume -31.6% vs normal; last close ₹1,627.70, +0.8% from the pivot | no | clear uptrend, shakeout, upper half, above 10wk, no wedge, breakout volume, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-06 over the pivot ₹1,780.00 on volume +65.2% vs normal; last close ₹1,627.70, -8.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, shakeout, no wedge, rs recovery |
| Cup with handle | 2025-12-29 | Breakout on 2026-02-10 over the pivot ₹1,699.90 on volume +19.8% vs normal; last close ₹1,627.70, -4.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, no wedge, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
