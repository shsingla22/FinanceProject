# STAR — Strides Pharma Science Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 33 sessions; pivot ₹1,116.40 is 15.1% above the last close ₹969.70.** Does not qualify — fails clear uptrend, flat depth, sideways, rs recovery, rs outperform.

![weekly chart with the general market](../charts/STAR.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +10.1%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-02-02 (26.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.74x the average day of the 10 weeks before them — lighter — week by week 0.64x → 0.98x → 0.59x (mixed), while the price went +0.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (339,501 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 218,373 | 0.64x | +0.2% |
| 2026-12-04 | 5 | 332,880 | 0.98x | +2.0% |
| 2026-12-11 | 5 | 199,310 | 0.59x | -1.9% |
| **The 3 weeks** | 14 | 252,460 | **0.74x** | **+0.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹969.70 | ₹1,260.90 | ₹768.65 | 23.1% | ₹1,016.00 | ₹1,058.59 | 330,167 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,116.40 | 2026-10-27 | ₹1,116.40 |
| low −16% | 2026-11-23 | ₹938.00 |
| Pivot | 2026-10-27 | ₹1,116.40 |
| Last close | 2026-12-11 | ₹969.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.5% under the year's high ₹1,260.90 (2026-09-21) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.2% from ₹768.65 (2026-01-29) to ₹1,116.40 (2026-10-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 7.3%, 5.4%, 7.5%, 4.6%, 5.0%, 4.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 48.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 33 sessions (6.6 weeks) from 2026-10-27 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.0% from the base's high ₹1,116.40 to its low ₹938.00 (2026-11-23) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -10.8% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +1.5% from the double bottom pivot ₹1,100.00 (breakout 2026-09-07) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.0% down from the top, 0.9 months from the start (2026-10-27) to the low (2026-11-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.6 weeks, 2026-10-27 to 2026-12-11 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30, 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 89 then 90 (first third = 100); -18.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.1% over 12 weeks (2026-09-18 → 2026-12-11) and has improved for 0 weeks since; still 25.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -2.0%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -18.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-23 | Breakout on 2026-09-07 over the pivot ₹1,100.00 on volume +678.4% vs normal; last close ₹969.70, -11.8% from the pivot (another base of the same kind, from 2026-05-12, broke out the same day) | no | vs market, base length, rs recovery |
| Flat base | 2026-06-23 | Breakout on 2026-09-07 over the pivot ₹1,149.80 on volume +678.4% vs normal; last close ₹969.70, -15.7% from the pivot | no | flat depth, sideways, rs recovery |
| Base on top of base | 2026-04-07 | Breakout on 2026-04-23 over the pivot ₹1,019.80 on volume +317.8% vs normal; last close ₹969.70, -4.9% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs in base |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-01 over the pivot ₹952.85 on volume -20.8% vs normal; last close ₹969.70, +1.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, breakout volume, consolidation |
| Double bottom | 2026-02-10 | Breakout on 2026-03-12 over the pivot ₹909.00 on volume -49.8% vs normal; last close ₹969.70, +6.7% from the pivot | no | clear uptrend, depth, base length, breakout volume |
| Double bottom | 2025-11-03 | Breakout on 2026-01-06 over the pivot ₹973.90 on volume +78.3% vs normal; last close ₹969.70, -0.4% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
