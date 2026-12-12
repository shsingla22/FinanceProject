# RITES — RITES Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 238 sessions; pivot ₹244.59 is 35.9% above the last close ₹179.99.** Does not qualify — fails clear uptrend, base length, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/RITES.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -21.6%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-07-02 (8.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.18x the average day of the 10 weeks before them — lighter — week by week 0.18x → 0.18x → 0.19x (mixed), while the price went -3.8%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,673,709 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 483,537 | 0.18x | +0.7% |
| 2026-12-04 | 5 | 476,567 | 0.18x | -1.7% |
| 2026-12-11 | 5 | 509,799 | 0.19x | -2.8% |
| **The 3 weeks** | 14 | 490,427 | **0.18x** | **-3.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹179.99 | ₹257.38 | ₹175.00 | 30.1% | ₹191.93 | ₹206.21 | 2,557,526 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹257.38 | 2025-12-26 | ₹257.38 |
| 1st bottom | 2026-03-30 | ₹175.00 |
| middle of the W | 2026-07-07 | ₹244.59 |
| 2nd bottom +2.6% | 2026-12-11 | ₹179.56 |
| Pivot | 2026-07-07 | ₹244.59 |
| Last close | 2026-12-11 | ₹179.99 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.6% under the year's high ₹316.00 (2025-06-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 33.8% from ₹192.40 (2025-03-03) to ₹257.38 (2025-12-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 3.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-20) traded 20.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 6 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03, 2026-07-10, 2026-10-01, 2026-10-16); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 32.0% from the peak ₹257.38 (2025-12-26) to the low ₹175.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 32.0% against the Nifty 500's 14.8% over the same weeks: 2.2x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.5 months, 2025-12-26 to 2026-12-11 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹179.56 (2026-12-11) is +2.6% against the first ₹175.00 (2026-03-30) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹244.59 (2026-07-07) is 5.0% below the peak ₹257.38 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹244.59 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 32.0% down from the top, 11.5 months from the start (2025-12-26) to the second bottom (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 47.6 weeks, 2025-12-26 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-01-02); 6 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 91 (first third = 100); -30.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.1% over 50 weeks (2025-12-26 → 2026-12-11) and has improved for 0 weeks since; still 30.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -10.2%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-07 | Right side of the W forming for 87 sessions; pivot ₹219.00 is 21.7% above the last close ₹179.99 | no | clear uptrend, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-10-15 | Right side of the W forming for 40 sessions; pivot ₹208.95 is 16.1% above the last close ₹179.99 | no | clear uptrend, prior uptrend, vs market, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-10-15 | Flat base forming for 40 sessions; pivot ₹219.00 is 21.7% above the last close ₹179.99 | no | clear uptrend, prior uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-07-07 | Breakout on 2026-08-06 over the pivot ₹228.85 on volume -54.3% vs normal; last close ₹179.99, -21.4% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2025-12-26 | Breakout on 2026-07-01 over the pivot ₹230.85 on volume +12150.7% vs normal; last close ₹179.99, -22.0% from the pivot — since fallen below the base's last low (another base of the same kind, from 2026-05-08, broke out the same day) | no | clear uptrend, rounded, handle length, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-05-08 | Breakout on 2026-07-01 over the pivot ₹216.94 on volume +12150.7% vs normal; last close ₹179.99, -17.0% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-17 | Breakout on 2026-07-01 over the pivot ₹230.85 on volume +12150.7% vs normal; last close ₹179.99, -22.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three bottoms, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
