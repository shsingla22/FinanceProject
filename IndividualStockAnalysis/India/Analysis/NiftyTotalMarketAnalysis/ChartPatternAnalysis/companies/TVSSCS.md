# TVSSCS — TVS Supply Chain Solutions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹149.90 is 21.2% above the last close ₹123.68.** Does not qualify — fails flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TVSSCS.png)

**The market around it.** It ranks 782 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +17.9%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-08-23 (3.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.41x the average day of the 10 weeks before them — lighter — week by week 0.55x → 0.47x → 0.25x (falling), while the price went -7.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,865,858 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,031,924 | 0.55x | -5.6% |
| 2026-12-04 | 5 | 873,387 | 0.47x | -2.3% |
| 2026-12-11 | 5 | 459,768 | 0.25x | +0.2% |
| **The 3 weeks** | 14 | 770,962 | **0.41x** | **-7.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹123.68 | ₹149.90 | ₹90.32 | 17.5% | ₹121.03 | ₹127.61 | 1,804,032 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹149.90 | 2026-11-17 | ₹149.90 |
| low −20% | 2026-12-08 | ₹120.33 |
| Pivot | 2026-11-17 | ₹149.90 |
| Last close | 2026-12-11 | ₹123.68 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 66.0% from ₹90.32 (2026-03-30) to ₹149.90 (2026-11-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 14.9%, 7.0%, 7.7%, 4.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 12.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-17 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 19.7% from the base's high ₹149.90 to its low ₹120.33 (2026-12-08) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -10.2% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +18.2% from the cup with handle pivot ₹126.85 (breakout 2026-06-05) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.7% down from the top, 0.7 months from the start (2026-11-17) to the low (2026-12-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-17 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 94 (first third = 100); -8.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.2% over 16 weeks (2026-07-10 → 2026-10-30) and has improved for 6 weeks since; still 15.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +2.9%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-24 | Breakout on 2026-09-18 over the pivot ₹133.66 on volume +50.1% vs normal; last close ₹123.68, -7.5% from the pivot | no | vs market, base length, second bottom, consolidation |
| Cup with handle | 2026-02-13 | Breakout on 2026-06-05 over the pivot ₹127.50 on volume +763.8% vs normal; last close ₹123.68, -3.0% from the pivot (another base of the same kind, from 2026-05-08, broke out the same day) | no | clear uptrend, vs market, rounded, upper half, above 10wk, no wedge, rs recovery |
| Double bottom | 2026-05-08 | Breakout on 2026-06-05 over the pivot ₹126.85 on volume +763.8% vs normal; last close ₹123.68, -2.5% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs recovery |
| Flat base | 2026-05-08 | Breakout on 2026-06-05 over the pivot ₹127.50 on volume +763.8% vs normal; last close ₹123.68, -3.0% from the pivot | no | clear uptrend, flat length, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
