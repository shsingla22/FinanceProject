# FLAIR — FLAIR WRITING INDUST LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 91 sessions; pivot ₹263.80 is 12.9% above the last close ₹233.75.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/FLAIR.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,093). It ranks 1,093 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -18.7%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-12-01 (3.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.45x the average day of the 10 weeks before them — heavier — week by week 7.23x → 0.79x → 0.28x (falling), while the price went -2.8%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (113,245 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 818,849 | 7.23x | +2.9% |
| 2026-12-04 | 5 | 89,355 | 0.79x | -3.4% |
| 2026-12-11 | 5 | 31,822 | 0.28x | -2.3% |
| **The 3 weeks** | 14 | 277,234 | **2.45x** | **-2.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹233.75 | ₹345.00 | ₹216.82 | 32.2% | ₹237.20 | ₹251.05 | 164,041 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹263.80 | 2026-08-03 | ₹263.80 |
| low −18% | 2026-10-01 | ₹216.82 |
| Pivot | 2026-08-03 | ₹263.80 |
| Last close | 2026-12-11 | ₹233.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.1% under the year's high ₹357.00 (2025-07-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 8.6% from ₹242.90 (2026-07-24) to ₹263.80 (2026-08-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 13.4%, 2.3%, 6.8%, 9.9%, 6.7%, 4.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 33.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 1 such down week(s) (2026-11-20) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 91 sessions (18.2 weeks) from 2026-08-03 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.8% from the base's high ₹263.80 to its low ₹216.82 (2026-10-01) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -12.9% from the cup with handle pivot ₹302.95 (breakout 2026-04-08) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.8% down from the top, 1.9 months from the start (2026-08-03) to the low (2026-10-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 18.2 weeks, 2026-08-03 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-20); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 97 (first third = 100); -9.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.9% over 30 weeks (2026-05-15 → 2026-12-11) and has improved for 0 weeks since; still 34.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -12.9%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-10-16 | Ascending base forming for 39 sessions; pivot ₹259.98 is 11.2% above the last close ₹233.75 | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-11-07 | Breakout on 2026-04-17 over the pivot ₹329.60 on volume +149.4% vs normal; last close ₹233.75, -29.1% from the pivot — since fallen below the base's last low | no | vs market, second bottom, handle length, upper half, above 10wk, handle drop |
| Base on top of base | 2026-02-12 | Breakout on 2026-04-17 over the pivot ₹329.60 on volume +149.4% vs normal; last close ₹233.75, -29.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | on top |
| Double bottom | 2026-02-12 | Breakout on 2026-04-16 over the pivot ₹325.60 on volume +14.9% vs normal; last close ₹233.75, -28.2% from the pivot — since fallen below the base's last low | no | vs market, base length, second bottom, upper half, above 10wk, no wedge, handle drop, breakout volume |
| Cup with handle | 2026-03-18 | Breakout on 2026-04-08 over the pivot ₹302.95 on volume -50.6% vs normal; last close ₹233.75, -22.8% from the pivot — since fallen below the base's last low | no | rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation |
| Double bottom | 2026-01-14 | Breakout on 2026-02-12 over the pivot ₹313.90 on volume +403.1% vs normal; last close ₹233.75, -25.5% from the pivot | no | depth, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
