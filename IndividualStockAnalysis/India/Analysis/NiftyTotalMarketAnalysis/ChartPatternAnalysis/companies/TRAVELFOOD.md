# TRAVELFOOD — Travel Food Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 43 sessions; pivot ₹1,232.70 is 10.6% above the last close ₹1,114.70.** Does not qualify — fails clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TRAVELFOOD.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -12.6%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-07-14 (1.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.51x the average day of the 10 weeks before them — lighter — week by week 0.48x → 0.59x → 0.39x (mixed), while the price went +0.6%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (51,203 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 24,500 | 0.48x | +2.4% |
| 2026-12-11 | 5 | 30,014 | 0.59x | -0.2% |
| 2026-12-15 (in progress) | 2 | 19,888 | 0.39x | -1.6% |
| **The 3 weeks** | 12 | 26,029 | **0.51x** | **+0.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,114.70 | ₹1,470.90 | ₹1,035.30 | 24.2% | ₹1,152.38 | ₹1,242.52 | 42,350 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,232.70 | 2026-10-14 | ₹1,232.70 |
| low −11% | 2026-10-23 | ₹1,098.00 |
| Pivot | 2026-10-14 | ₹1,232.70 |
| Last close | 2026-12-15 | ₹1,114.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.2% under the year's high ₹1,470.90 (2026-08-07) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.1% from ₹1,035.30 (2026-01-27) to ₹1,232.70 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 4.8%, 6.4%, 3.3%, 3.4%, 3.8%, 3.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 21.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 43 sessions (8.6 weeks) from 2026-10-14 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 10.9% from the base's high ₹1,232.70 to its low ₹1,098.00 (2026-10-23) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -5.0% from the cup with handle pivot ₹1,298.00 (breakout 2026-04-08) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.9% down from the top, 0.3 months from the start (2026-10-14) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.6 weeks, 2026-10-14 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 88 (first third = 100); -14.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.7% over 37 weeks (2026-04-02 → 2026-12-15) and has improved for 0 weeks since; still 24.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -15.2%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-08 | Breakout on 2026-08-07 over the pivot ₹1,396.50 on volume +2356.2% vs normal; last close ₹1,114.70, -20.2% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows |
| Ascending base | 2026-03-30 | Breakout on 2026-08-07 over the pivot ₹1,384.00 on volume +2356.2% vs normal; last close ₹1,114.70, -19.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Double bottom | 2025-11-27 | Breakout on 2026-06-19 over the pivot ₹1,352.90 on volume -38.8% vs normal; last close ₹1,114.70, -17.6% from the pivot | no | vs market, base length, breakout volume, heavy selling, rs recovery |
| Cup with handle | 2025-11-27 | Breakout on 2026-04-08 over the pivot ₹1,298.00 on volume -16.7% vs normal; last close ₹1,114.70, -14.1% from the pivot — since fallen below the base's last low (another base of the same kind, from 2026-02-23, broke out the same day) | no | vs market, shakeout, upper half, no wedge, breakout volume |
| Flat base | 2026-02-23 | Breakout on 2026-04-08 over the pivot ₹1,298.00 on volume -16.7% vs normal; last close ₹1,114.70, -14.1% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume |
| Double bottom | 2026-02-23 | Breakout on 2026-03-30 over the pivot ₹1,207.50 on volume +352.3% vs normal; last close ₹1,114.70, -7.7% from the pivot | no | clear uptrend, prior uptrend, base length, consolidation, rs recovery, rs outperform |
| Ascending base | 2025-07-14 | Breakout on 2026-02-11 over the pivot ₹1,187.80 on volume -29.3% vs normal; last close ₹1,114.70, -6.2% from the pivot | no | three pullbacks, higher lows, market pullbacks, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
