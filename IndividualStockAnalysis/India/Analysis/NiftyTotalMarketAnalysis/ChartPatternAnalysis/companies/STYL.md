# STYL — Seshaasai Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-08-07 over the pivot ₹407.15 on volume +97.1% vs normal; last close ₹263.20, -35.4% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways, consolidation, rs recovery.

**§11:** -35.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/STYL.png)

**The market around it.** It ranks 755 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -11.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-09-30 (1.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.48x the average day of the 10 weeks before them — heavier — week by week 0.42x → 1.27x → 4.66x (rising), while the price went -6.3%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (98,820 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 41,480 | 0.42x | +1.9% |
| 2026-12-11 | 5 | 125,220 | 1.27x | -8.1% |
| 2026-12-15 (in progress) | 2 | 460,796 | 4.66x | +0.0% |
| **The 3 weeks** | 12 | 146,258 | **1.48x** | **-6.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹263.20 | ₹433.85 | ₹209.11 | 39.3% | ₹299.34 | ₹335.28 | 100,515 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹407.15 | 2026-07-15 | ₹407.15 |
| low −16% | 2026-07-28 | ₹342.05 |
| Pivot | 2026-07-15 | ₹407.15 |
| Breakout | 2026-08-07 | ₹407.75 |
| Last close | 2026-12-15 | ₹263.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.9% under the year's high ₹437.45 (2025-09-30); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 94.7% from ₹209.11 (2026-03-30) to ₹407.15 (2026-07-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.5%; the stock's usual weekly range 9.2%); ranges 15.8%, 10.6%, 13.5%, 14.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 48.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-07-15 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.0% from the base's high ₹407.15 to its low ₹342.05 (2026-07-28) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -10.3% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +62.9% from the cup with handle pivot ₹249.90 (breakout 2026-04-21) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +97.1% against the 50-day average on 2026-08-07 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹407.75, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.0% down from the top, 0.4 months from the start (2026-07-15) to the low (2026-07-28) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-07-15 to 2026-08-06 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-17, 2026-08-06), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 87 then 97 (first third = 100); -4.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 44.5% over 27 weeks (2025-10-03 → 2026-04-10) and has improved for 17 weeks since; still 11.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-06: the stock +60.8%, the Nifty 500 +4.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +22.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-08 | Breakout on 2026-06-22 over the pivot ₹298.90 on volume +299.1% vs normal; last close ₹263.20, -11.9% from the pivot | no | clear uptrend, flat depth, rs recovery |
| Double bottom | 2026-01-07 | Breakout on 2026-06-16 over the pivot ₹274.90 on volume +47.8% vs normal; last close ₹263.20, -4.3% from the pivot | no | clear uptrend, prior uptrend, vs market, rs recovery, rs outperform |
| Base on top of base | 2026-04-21 | Breakout on 2026-05-07 over the pivot ₹263.38 on volume +164.9% vs normal; last close ₹263.20, -0.1% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-03-10 | Breakout on 2026-04-21 over the pivot ₹249.90 on volume +37.7% vs normal; last close ₹263.20, +5.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-02-11 | Breakout on 2026-03-09 over the pivot ₹253.86 on volume +362.6% vs normal; last close ₹263.20, +3.7% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
