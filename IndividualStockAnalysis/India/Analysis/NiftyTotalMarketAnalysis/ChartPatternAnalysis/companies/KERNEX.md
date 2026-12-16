# KERNEX — KERNEX MICROSYS(I) LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 43 sessions; pivot ₹1,848.50 is 21.5% above the last close ₹1,520.80.** Does not qualify — fails clear uptrend, flat depth, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/KERNEX.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,035). It ranks 1,035 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +46.4%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-12-20 (21.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.57x the average day of the 10 weeks before them — lighter — week by week 0.53x → 0.61x → 0.57x (mixed), while the price went -4.9%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (132,613 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 70,294 | 0.53x | -2.9% |
| 2026-12-11 | 5 | 80,327 | 0.61x | -1.3% |
| 2026-12-15 (in progress) | 2 | 75,946 | 0.57x | -0.7% |
| **The 3 weeks** | 12 | 75,416 | **0.57x** | **-4.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,520.80 | ₹2,580.00 | ₹850.00 | 41.0% | ₹1,626.91 | ₹1,848.72 | 115,946 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,848.50 | 2026-11-16 | ₹1,848.50 |
| low −19% | 2026-12-11 | ₹1,500.00 |
| Pivot | 2026-11-16 | ₹1,848.50 |
| Last close | 2026-12-15 | ₹1,520.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.5% under the year's high ₹2,580.00 (2026-08-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 114.0% from ₹850.00 (2026-03-30) to ₹1,818.70 (2026-10-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 7.3%; the stock's usual weekly range 12.1%); ranges 5.4%, 12.8%, 5.7%, 6.6%, 8.2%, 2.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 30.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 43 sessions (8.6 weeks) from 2026-10-14 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 18.9% from the base's high ₹1,848.50 to its low ₹1,500.00 (2026-12-11) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -10.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -23.0% from the cup with handle pivot ₹2,362.00 (breakout 2026-08-04) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.5% down from the top, 1.9 months from the start (2026-10-14) to the low (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.6 weeks, 2026-10-14 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 85 (first third = 100); -21.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 39.2% over 19 weeks (2026-08-07 → 2026-12-15) and has improved for 0 weeks since; still 39.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -25.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -14.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-06 | Breakout on 2026-08-05 over the pivot ₹2,445.00 on volume -7.3% vs normal; last close ₹1,520.80, -37.8% from the pivot — since fallen below the base's last low | no | flat length, flat depth, breakout volume, consolidation |
| Cup with handle | 2026-07-06 | Breakout on 2026-08-04 over the pivot ₹2,362.00 on volume -22.4% vs normal; last close ₹1,520.80, -35.6% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume, consolidation |
| High tight flag | 2026-05-08 | Breakout on 2026-05-29 over the pivot ₹1,626.00 on volume +857.6% vs normal; last close ₹1,520.80, -6.5% from the pivot | no | pole gain, flag volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
