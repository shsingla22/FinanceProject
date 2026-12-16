# ARVINDFASN — Arvind Fashions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 241 sessions; pivot ₹495.00 is 44.3% above the last close ₹343.15.** Does not qualify — fails base length, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ARVINDFASN.png)

**The market around it.** It ranks 790 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -29.1%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-03-08 (7.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.38x the average day of the 10 weeks before them — heavier — week by week 2.31x → 0.51x → 1.25x (mixed), while the price went -1.7%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (371,737 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 858,571 | 2.31x | +2.5% |
| 2026-12-11 | 5 | 188,699 | 0.51x | -3.8% |
| 2026-12-15 (in progress) | 2 | 465,356 | 1.25x | -0.4% |
| **The 3 weeks** | 12 | 513,922 | **1.38x** | **-1.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹343.15 | ₹530.50 | ₹333.95 | 35.3% | ₹356.48 | ₹418.01 | 430,542 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹530.50 | 2025-12-24 | ₹530.50 |
| 1st bottom | 2026-03-30 | ₹366.20 |
| middle of the W | 2026-05-06 | ₹495.00 |
| 2nd bottom +2.0% | 2026-10-01 | ₹373.35 |
| Pivot | 2026-05-06 | ₹495.00 |
| Last close | 2026-12-15 | ₹343.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.4% under the year's high ₹579.00 (2025-09-17); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 65.7% from ₹320.20 (2025-04-07) to ₹530.50 (2025-12-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 4.8%, 9.1%, 5.3%, 10.3%, 5.9%, 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-20) traded 56.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-08, 2026-11-08, 2026-11-20, 2026-12-04); 2 such down week(s) (2026-07-24, 2026-11-13) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 31.0% from the peak ₹530.50 (2025-12-24) to the low ₹366.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.0% against the Nifty 500's 14.8% over the same weeks: 2.1x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.7 months, 2025-12-24 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹373.35 (2026-10-01) is +2.0% against the first ₹366.20 (2026-03-30) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹495.00 (2026-05-06) is 6.7% below the peak ₹530.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹495.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 31.0% down from the top, 9.2 months from the start (2025-12-24) to the second bottom (2026-10-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 48.2 weeks, 2025-12-24 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 3 down week(s) on 2x+ the 10-week average volume (2026-01-23, 2026-07-24, 2026-11-13); 4 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 84 (first third = 100); -34.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.8% over 51 weeks (2025-12-26 → 2026-12-15) and has improved for 0 weeks since; still 34.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -25.7%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-11-03 | Ascending base forming for 30 sessions; pivot ₹374.90 is 9.3% above the last close ₹343.15 | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-05-06 | Breakout on 2026-06-17 over the pivot ₹479.85 on volume -1.5% vs normal; last close ₹343.15, -28.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
