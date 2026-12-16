# STAR — Strides Pharma Science Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 35 sessions; pivot ₹1,116.40 is 16.3% above the last close ₹959.90.** Does not qualify — fails clear uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/STAR.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +7.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-02-02 (26.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.79x the average day of the 10 weeks before them — about the same — week by week 1.01x → 0.61x → 0.68x (mixed), while the price went -1.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (328,288 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 332,880 | 1.01x | +2.0% |
| 2026-12-11 | 5 | 199,310 | 0.61x | -1.9% |
| 2026-12-15 (in progress) | 2 | 223,343 | 0.68x | -1.0% |
| **The 3 weeks** | 12 | 258,970 | **0.79x** | **-1.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹959.90 | ₹1,260.90 | ₹768.65 | 23.9% | ₹1,003.46 | ₹1,052.15 | 322,056 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,116.40 | 2026-10-27 | ₹1,116.40 |
| low −16% | 2026-11-23 | ₹938.00 |
| Pivot | 2026-10-27 | ₹1,116.40 |
| Last close | 2026-12-15 | ₹959.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.5% under the year's high ₹1,260.90 (2026-09-21) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.2% from ₹768.65 (2026-01-29) to ₹1,116.40 (2026-10-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 5.4%, 7.5%, 4.6%, 5.0%, 4.8%, 2.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 27.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 35 sessions (7.0 weeks) from 2026-10-27 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.0% from the base's high ₹1,116.40 to its low ₹938.00 (2026-11-23) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -10.9% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +1.5% from the double bottom pivot ₹1,100.00 (breakout 2026-09-07) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.0% down from the top, 0.9 months from the start (2026-10-27) to the low (2026-11-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.0 weeks, 2026-10-27 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30, 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 88 (first third = 100); -18.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.7% over 13 weeks (2026-09-18 → 2026-12-15) and has improved for 0 weeks since; still 25.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -11.6%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-23 | Breakout on 2026-09-07 over the pivot ₹1,100.00 on volume +678.4% vs normal; last close ₹959.90, -12.7% from the pivot (another base of the same kind, from 2026-05-12, broke out the same day) | no | vs market, base length, rs recovery |
| Flat base | 2026-06-23 | Breakout on 2026-09-07 over the pivot ₹1,149.80 on volume +678.4% vs normal; last close ₹959.90, -16.5% from the pivot | no | flat depth, sideways, rs recovery |
| Base on top of base | 2026-04-07 | Breakout on 2026-04-23 over the pivot ₹1,019.80 on volume +317.8% vs normal; last close ₹959.90, -5.9% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs in base |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-01 over the pivot ₹952.85 on volume -20.8% vs normal; last close ₹959.90, +0.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, breakout volume, consolidation |
| Double bottom | 2026-02-10 | Breakout on 2026-03-12 over the pivot ₹909.00 on volume -49.8% vs normal; last close ₹959.90, +5.6% from the pivot | no | clear uptrend, depth, base length, breakout volume |
| Double bottom | 2025-11-03 | Breakout on 2026-01-06 over the pivot ₹973.90 on volume +78.3% vs normal; last close ₹959.90, -1.4% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
