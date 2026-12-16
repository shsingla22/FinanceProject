# IDEA — Vodafone Idea Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 23 sessions; pivot ₹12.26 is 6.6% above the last close ₹11.50.** Does not qualify — fails clear uptrend, vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/IDEA.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +7.1%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-03-09 (19.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.89x the average day of the 10 weeks before them — about the same — week by week 1.03x → 0.71x → 0.97x (mixed), while the price went -0.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (368,858,535 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 379,445,507 | 1.03x | +3.4% |
| 2026-12-11 | 5 | 263,455,469 | 0.71x | -1.8% |
| 2026-12-15 (in progress) | 2 | 359,144,568 | 0.97x | -2.0% |
| **The 3 weeks** | 12 | 327,732,834 | **0.89x** | **-0.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹11.50 | ₹15.79 | ₹8.13 | 27.2% | ₹12.00 | ₹13.35 | 328,161,082 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹13.15 | 2026-11-12 | ₹13.15 |
| 1st bottom | 2026-11-30 | ₹11.50 |
| middle of the W | 2026-12-03 | ₹12.26 |
| 2nd bottom -2.7% | 2026-12-14 | ₹11.19 |
| Pivot | 2026-12-03 | ₹12.26 |
| Last close | 2026-12-15 | ₹11.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.7% under the year's high ₹15.79 (2026-09-09) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 61.7% from ₹8.13 (2026-04-02) to ₹13.15 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 6.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 54.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.9% from the peak ₹13.15 (2026-11-12) to the low ₹11.19 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.9% against the Nifty 500's 1.4% over the same weeks: 10.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-12 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹11.19 (2026-12-14) is -2.7% against the first ₹11.50 (2026-11-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹12.26 (2026-12-03) is 6.8% below the peak ₹13.15 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹12.26 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.9% down from the top, 1.1 months from the start (2026-11-12) to the second bottom (2026-12-14) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-12 to 2026-12-15 — a square box (4–7 weeks, 14.9% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 93 (first third = 100); -10.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.6% over 28 weeks (2026-06-05 → 2026-12-15) and has improved for 0 weeks since; still 28.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -23.1%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -12.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 23 sessions; pivot ₹13.15 is 14.3% above the last close ₹11.50 | no | clear uptrend, flat length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-06-15 | Breakout on 2026-09-07 over the pivot ₹15.37 on volume +74.0% vs normal; last close ₹11.50, -25.2% from the pivot — since fallen below the base's last low | no | flat depth |
| Cup with handle | 2026-06-15 | Breakout on 2026-08-25 over the pivot ₹14.31 on volume +298.6% vs normal; last close ₹11.50, -19.6% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
