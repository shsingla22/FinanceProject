# KUSUMGAR — KUSUMGAR LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 57 sessions; pivot ₹608.00 is 13.5% above the last close ₹535.85.** Does not qualify — fails vs market, base length, rs in base.

![weekly chart with the general market](../charts/KUSUMGAR.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 735). Its size segment is the Nifty Microcap 250. Over the last year: the stock -11.1%, Nifty 500 +4.0%, Nifty Microcap 250 -1.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-07-15 (0.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.74x the average day of the 10 weeks before them — lighter — week by week 0.55x → 0.43x → 1.99x (mixed), while the price went +0.9%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (262,580 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 143,603 | 0.55x | +2.1% |
| 2026-12-11 | 5 | 112,298 | 0.43x | -2.3% |
| 2026-12-15 (in progress) | 2 | 523,420 | 1.99x | +1.1% |
| **The 3 weeks** | 12 | 193,862 | **0.74x** | **+0.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹535.85 | ₹659.50 | ₹505.40 | 18.8% | ₹544.44 | — | 218,716 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹652.00 | 2026-09-23 | ₹652.00 |
| 1st bottom | 2026-10-30 | ₹526.00 |
| middle of the W | 2026-11-05 | ₹608.00 |
| 2nd bottom -3.9% | 2026-11-20 | ₹505.40 |
| Pivot | 2026-11-05 | ₹608.00 |
| Last close | 2026-12-15 | ₹535.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 49 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 49 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 5 (range ≤ 6.3%; the stock's usual weekly range 10.6%); ranges 8.4%, 5.6%, 3.8%, 5.4%, 2.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 28.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 22.5% from the peak ₹652.00 (2026-09-23) to the low ₹505.40 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.5% against the Nifty 500's 6.6% over the same weeks: 3.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.7 months, 2026-09-23 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹505.40 (2026-11-20) is -3.9% against the first ₹526.00 (2026-10-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹608.00 (2026-11-05) is 6.7% below the peak ₹652.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹608.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.5% down from the top, 1.9 months from the start (2026-09-23) to the second bottom (2026-11-20) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.4 weeks, 2026-09-23 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 87 then 83 (first third = 100); -20.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Flat base forming for 28 sessions; pivot ₹608.00 is 13.5% above the last close ₹535.85 | no | prior uptrend, flat depth, rs in base |
| Double bottom | 2026-08-10 | Breakout on 2026-09-23 over the pivot ₹622.70; last close ₹535.85, -13.9% from the pivot | no | vs market, base length, consolidation |
| Flat base | 2026-07-16 | Breakout on 2026-08-06 over the pivot ₹648.00; last close ₹535.85, -17.3% from the pivot — since fallen below the base's last low | no | flat length, flat depth, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
