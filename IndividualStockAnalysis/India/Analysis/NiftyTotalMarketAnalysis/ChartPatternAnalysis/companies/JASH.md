# JASH — JASH ENGINEERING LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 20 sessions; pivot ₹568.40 is 2.6% above the last close ₹554.25.** Does not qualify — fails flat length, rs recovery.

![weekly chart with the general market](../charts/JASH.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 939). It ranks 939 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +27.2%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-10-30 (7.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹327.10 on 2026-03-30, with the Nifty 500 in a correction, and is +69.4% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.30x the average day of the 10 weeks before them — lighter — week by week 0.24x → 0.39x → 0.20x (mixed), while the price went +8.3%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (592,725 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 144,725 | 0.24x | +5.2% |
| 2026-12-11 | 5 | 231,787 | 0.39x | +3.6% |
| 2026-12-15 (in progress) | 2 | 116,493 | 0.20x | -0.6% |
| **The 3 weeks** | 12 | 176,295 | **0.30x** | **+8.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹554.25 | ₹619.40 | ₹327.10 | 10.5% | ₹532.52 | ₹514.51 | 183,029 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −12% | 2026-11-30 | ₹499.10 |
| base high ₹568.40 | 2026-12-10 | ₹568.40 |
| Pivot | 2026-12-10 | ₹568.40 |
| Last close | 2026-12-15 | ₹554.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.5% under the year's high ₹619.40 (2026-09-30); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 73.3% from ₹327.10 (2026-03-30) to ₹567.00 (2026-11-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 10.6%, 6.0%, 9.1%, 7.6%, 3.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 43.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-17 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 12.2% from the base's high ₹568.40 to its low ₹499.10 (2026-11-30) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +4.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +28.9% from the cup with handle pivot ₹440.00 (breakout 2026-06-05) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.0% down from the top, 0.4 months from the start (2026-11-17) to the low (2026-11-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-17 to 2026-12-15 — a square box (4–7 weeks, 12.0% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 104 then 105 (first third = 100); +3.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.0% over 8 weeks (2026-10-01 → 2026-11-27) and has improved for 3 weeks since; still 13.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +10.1%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-21 | Second base forming for 59 sessions; pivot ₹619.40 is 11.8% above the last close ₹554.25 | no | clear uptrend, on top, rs in base, rs recovery |
| Double bottom | 2026-06-23 | Breakout on 2026-09-21 over the pivot ₹528.00 on volume +10463.5% vs normal; last close ₹554.25, +5.0% from the pivot | no | clear uptrend, vs market, second bottom, upper half, above 10wk |
| Cup with handle | 2026-04-24 | Breakout on 2026-06-05 over the pivot ₹440.00 on volume +160.2% vs normal; last close ₹554.25, +26.0% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, consolidation, rs recovery, rs outperform |
| Flat base | 2026-04-24 | Breakout on 2026-06-05 over the pivot ₹440.00 on volume +160.2% vs normal; last close ₹554.25, +26.0% from the pivot | no | clear uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
