# JTEKTINDIA — JTEKT INDIA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 27 sessions; pivot ₹127.00 is 6.7% above the last close ₹119.08.** Does not qualify — fails clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JTEKTINDIA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 983). It ranks 983 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -17.0%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-01-12 (22.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.96x the average day of the 10 weeks before them — about the same — week by week 0.99x → 0.47x → 1.42x (mixed), while the price went -3.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (108,425 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 107,437 | 0.99x | -3.8% |
| 2026-12-04 | 5 | 51,037 | 0.47x | -1.7% |
| 2026-12-11 | 5 | 153,535 | 1.42x | +1.9% |
| **The 3 weeks** | 14 | 103,757 | **0.96x** | **-3.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹119.08 | ₹164.80 | ₹106.81 | 27.7% | ₹116.61 | ₹125.47 | 104,340 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −9% | 2026-11-06 | ₹116.05 |
| base high ₹127.00 | 2026-11-23 | ₹127.00 |
| Pivot | 2026-11-23 | ₹127.00 |
| Last close | 2026-12-11 | ₹119.08 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.6% under the year's high ₹171.31 (2025-11-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.7% from ₹106.81 (2026-10-26) to ₹125.68 (2026-11-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 13.8%, 6.1%, 6.4%, 8.5%, 3.6%, 5.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 69.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-11); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 27 sessions (5.4 weeks) from 2026-11-04 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 8.6% from the base's high ₹127.00 to its low ₹116.05 (2026-11-06) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.6% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -3.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -7.5% from the double bottom pivot ₹135.90 (breakout 2026-06-18) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.7% down from the top, 0.1 months from the start (2026-11-04) to the low (2026-11-06) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.4 weeks, 2026-11-04 to 2026-12-11 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 96 (first third = 100); -2.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.6% over 40 weeks (2026-02-27 → 2026-12-04) and has improved for 1 weeks since; still 23.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -1.4%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-11 | Breakout on 2026-07-01 over the pivot ₹140.00 on volume +10757.4% vs normal; last close ₹119.08, -14.9% from the pivot — since fallen below the base's last low (another base of the same kind, from 2026-02-27, broke out the same day) | no | clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Double bottom | 2026-02-27 | Breakout on 2026-07-01 over the pivot ₹148.97 on volume +10757.4% vs normal; last close ₹119.08, -20.1% from the pivot | no | clear uptrend, vs market, second bottom, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-05-11 | Breakout on 2026-06-18 over the pivot ₹135.90 on volume -15.5% vs normal; last close ₹119.08, -12.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2025-11-03 | Breakout on 2026-01-05 over the pivot ₹159.50 on volume +1220.1% vs normal; last close ₹119.08, -25.3% from the pivot | no | vs market, base length, second bottom, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
