# SFL — Sheela Foam Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹613.15 is 15.6% above the last close ₹530.25.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways, consolidation, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SFL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -10.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-12-09 (10.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.41x the average day of the 10 weeks before them — lighter — week by week 0.31x → 0.38x → 0.74x (rising), while the price went -8.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (202,430 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 63,367 | 0.31x | -4.1% |
| 2026-12-11 | 5 | 77,707 | 0.38x | -4.6% |
| 2026-12-15 (in progress) | 2 | 148,850 | 0.74x | +0.4% |
| **The 3 weeks** | 12 | 83,589 | **0.41x** | **-8.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹530.25 | ₹832.45 | ₹456.80 | 36.3% | ₹564.79 | ₹646.47 | 182,384 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹613.15 | 2026-11-23 | ₹613.15 |
| low −15% | 2026-12-14 | ₹518.50 |
| Pivot | 2026-11-23 | ₹613.15 |
| Last close | 2026-12-15 | ₹530.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.3% under the year's high ₹832.45 (2026-08-04) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 34.2% from ₹456.80 (2026-03-30) to ₹613.15 (2026-11-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 6.6%, 7.0%, 7.9%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 87.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-23 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 15.4% from the base's high ₹613.15 to its low ₹518.50 (2026-12-14) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -11.5% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -7.0% from the saucer with handle pivot ₹659.00 (breakout 2026-06-08) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.4% down from the top, 0.7 months from the start (2026-11-23) to the low (2026-12-14) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-23 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 93 (first third = 100); -9.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.7% over 19 weeks (2026-07-31 → 2026-12-11) and has improved for 1 weeks since; still 34.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -25.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-11-04 | Breakout on 2026-06-08 over the pivot ₹659.00 on volume +297.0% vs normal; last close ₹530.25, -19.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, saucer shallow, vs market, upper half, rs recovery |
| Base on top of base | 2026-05-15 | Breakout on 2026-06-08 over the pivot ₹659.00 on volume +297.0% vs normal; last close ₹530.25, -19.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Ascending base | 2026-03-25 | Breakout on 2026-05-15 over the pivot ₹594.00 on volume +3624.6% vs normal; last close ₹530.25, -10.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, market pullbacks, rs recovery, rs outperform |
| Cup with handle | 2026-02-05 | Breakout on 2026-05-07 over the pivot ₹569.55 on volume +93.5% vs normal; last close ₹530.25, -6.9% from the pivot | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
