# MUKANDLTD — MUKAND LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 21 sessions; pivot ₹154.17 is 14.8% above the last close ₹134.30.** Does not qualify — fails clear uptrend, flat length, flat depth, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/MUKANDLTD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,106). It ranks 1,106 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +1.0%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-02-23 (22.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.27x the average day of the 10 weeks before them — lighter — week by week 0.31x → 0.31x → 0.09x (mixed), while the price went -0.5%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (492,971 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 150,446 | 0.31x | -0.3% |
| 2026-12-04 | 5 | 154,906 | 0.31x | -0.9% |
| 2026-12-08 (in progress) | 2 | 43,078 | 0.09x | +0.7% |
| **The 3 weeks** | 11 | 132,952 | **0.27x** | **-0.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹134.30 | ₹190.70 | ₹114.31 | 29.6% | ₹146.16 | ₹142.53 | 406,054 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹154.17 | 2026-11-08 | ₹154.17 |
| low −15% | 2026-12-03 | ₹130.92 |
| Pivot | 2026-11-08 | ₹154.17 |
| Last close | 2026-12-08 | ₹134.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.2% under the year's high ₹190.70 (2026-10-07) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 34.9% from ₹114.31 (2026-03-16) to ₹154.17 (2026-11-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.6%); ranges 9.4%, 10.3%, 8.6%, 6.2%, 5.9%, 3.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 8.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-08 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 15.1% from the base's high ₹154.17 to its low ₹130.92 (2026-12-03) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -9.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +5.2% from the double bottom pivot ₹146.50 (breakout 2026-09-23) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.1% down from the top, 0.8 months from the start (2026-11-08) to the low (2026-12-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-08 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 90 (first third = 100); -12.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 31.3% over 9 weeks (2026-10-09 → 2026-12-08) and has improved for 0 weeks since; still 31.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -2.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -14.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-30 | Second base forming for 47 sessions; pivot ₹190.70 is 42.0% above the last close ₹134.30 | no | clear uptrend, short advance, on top, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-05-18 | Breakout on 2026-09-23 over the pivot ₹148.49 on volume +1472.4% vs normal; last close ₹134.30, -9.6% from the pivot | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2026-05-18 | Breakout on 2026-09-23 over the pivot ₹146.50 on volume +1472.4% vs normal; last close ₹134.30, -8.3% from the pivot (another base of the same kind, from 2026-07-16, broke out the same day) | no | clear uptrend, vs market, second bottom, upper half, above 10wk |
| Base on top of base | 2026-04-22 | Breakout on 2026-09-23 over the pivot ₹154.25 on volume +1472.4% vs normal; last close ₹134.30, -12.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, heavy selling, three bottoms |
| Double bottom | 2026-01-06 | Breakout on 2026-04-22 over the pivot ₹141.30 on volume +802.1% vs normal; last close ₹134.30, -5.0% from the pivot (another base of the same kind, from 2025-07-24, broke out the same day) | no | clear uptrend, rs recovery |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-22 over the pivot ₹141.30 on volume +802.1% vs normal; last close ₹134.30, -5.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, rs recovery |
| Double bottom | 2026-02-12 | Breakout on 2026-04-08 over the pivot ₹129.99 on volume -16.0% vs normal; last close ₹134.30, +3.3% from the pivot | no | clear uptrend, base length, breakout volume, rs recovery |
| Cup with handle | 2026-01-06 | Breakout on 2026-02-10 over the pivot ₹132.80 on volume +539.1% vs normal; last close ₹134.30, +1.1% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
