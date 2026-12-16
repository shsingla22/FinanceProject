# BEPL — BHANSALI ENG. POLYMERS LT

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 24 sessions; pivot ₹114.90 is 6.9% above the last close ₹107.44.** Does not qualify — fails clear uptrend, flat length, rs in base, rs recovery.

![weekly chart with the general market](../charts/BEPL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,002). It ranks 1,002 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +21.8%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-03-21 (21.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.34x the average day of the 10 weeks before them — lighter — week by week 0.30x → 0.43x → 0.19x (mixed), while the price went -1.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,131,224 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 338,587 | 0.30x | +0.5% |
| 2026-12-11 | 5 | 488,644 | 0.43x | +1.1% |
| 2026-12-15 (in progress) | 2 | 215,094 | 0.19x | -2.7% |
| **The 3 weeks** | 12 | 380,529 | **0.34x** | **-1.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹107.44 | ₹138.50 | ₹74.20 | 22.4% | ₹111.27 | ₹114.01 | 959,422 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −8% | 2026-11-26 | ₹106.11 |
| base high ₹114.90 | 2026-12-09 | ₹114.90 |
| Pivot | 2026-12-09 | ₹114.90 |
| Last close | 2026-12-15 | ₹107.44 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.2% under the year's high ₹138.50 (2026-07-21) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 54.5% from ₹74.20 (2026-03-09) to ₹114.66 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 4.4%, 5.1%, 3.9%, 5.3%, 6.3%, 4.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 64.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 7.7% from the base's high ₹114.90 to its low ₹106.11 (2026-11-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 7.7% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +13.6% from the cup with handle pivot ₹100.89 (breakout 2026-06-17) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.5% down from the top, 0.5 months from the start (2026-11-11) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-11-11 to 2026-12-15 — a square box (4–7 weeks, 7.5% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 97 (first third = 100); -6.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.1% over 9 weeks (2026-10-16 → 2026-12-15) and has improved for 0 weeks since; still 23.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +8.0%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-20 | Second base forming for 103 sessions; pivot ₹138.50 is 28.9% above the last close ₹107.44 | no | clear uptrend, rs recovery |
| Ascending base | 2026-04-23 | Breakout on 2026-09-08 over the pivot ₹132.88 on volume +4.1% vs normal; last close ₹107.44, -19.1% from the pivot — since fallen below the base's last low | no | clear uptrend, market pullbacks, breakout volume |
| Base on top of base | 2026-06-18 | Breakout on 2026-07-17 over the pivot ₹111.69 on volume +321.9% vs normal; last close ₹107.44, -3.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery |
| Base on top of base | 2026-04-21 | Breakout on 2026-06-18 over the pivot ₹106.54 on volume +585.9% vs normal; last close ₹107.44, +0.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery |
| Cup with handle | 2026-04-23 | Breakout on 2026-06-17 over the pivot ₹100.89 on volume +182.1% vs normal; last close ₹107.44, +6.5% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge, rs recovery |
| Double bottom | 2026-04-23 | Breakout on 2026-06-17 over the pivot ₹100.89 on volume +182.1% vs normal; last close ₹107.44, +6.5% from the pivot | no | clear uptrend, vs market, base length, rs recovery |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-15 over the pivot ₹94.20 on volume +57.4% vs normal; last close ₹107.44, +14.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, rs recovery, rs outperform |
| Double bottom | 2025-10-30 | Breakout on 2026-04-13 over the pivot ₹92.88 on volume +122.2% vs normal; last close ₹107.44, +15.7% from the pivot | no | clear uptrend, prior uptrend, vs market, rs recovery, rs outperform |
| Ascending base | 2026-02-10 | Breakout on 2026-04-09 over the pivot ₹90.00 on volume +77.0% vs normal; last close ₹107.44, +19.4% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs recovery, rs outperform |
| Double bottom | 2026-01-05 | Breakout on 2026-02-09 over the pivot ₹87.00 on volume +4.9% vs normal; last close ₹107.44, +23.5% from the pivot | no | clear uptrend, prior uptrend, base length, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
