# CRAMC — Canara Robeco Asset Management Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 234 sessions; pivot ₹294.00 is 35.7% above the last close ₹216.68.** Does not qualify — fails vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/CRAMC.png)

**The market around it.** It ranks 874 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -28.2%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-10-16 (1.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.70x the average day of the 10 weeks before them — lighter — week by week 0.66x → 0.77x → 0.59x (mixed), while the price went -5.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (354,627 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 233,591 | 0.66x | -0.0% |
| 2026-12-04 | 5 | 273,069 | 0.77x | -4.3% |
| 2026-12-08 (in progress) | 2 | 210,866 | 0.59x | -0.9% |
| **The 3 weeks** | 11 | 247,404 | **0.70x** | **-5.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹216.68 | ₹324.70 | ₹199.26 | 33.3% | ₹220.87 | ₹239.98 | 310,093 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹324.70 | 2025-12-29 | ₹324.70 |
| 1st bottom | 2026-03-09 | ₹214.20 |
| middle of the W | 2026-07-22 | ₹294.00 |
| 2nd bottom +0.8% | 2026-10-01 | ₹216.00 |
| Pivot | 2026-07-22 | ₹294.00 |
| Last close | 2026-12-08 | ₹216.68 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 49 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 49 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 6.2%; the stock's usual weekly range 10.3%); ranges 13.2%, 5.9%, 4.2%, 3.2%, 7.4%, 2.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 31.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17, 2026-07-24, 2026-10-16); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 34.0% from the peak ₹324.70 (2025-12-29) to the low ₹214.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 34.0% against the Nifty 500's 8.5% over the same weeks: 4.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.3 months, 2025-12-29 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹216.00 (2026-10-01) is +0.8% against the first ₹214.20 (2026-03-09) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹294.00 (2026-07-22) is 9.5% below the peak ₹324.70 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹294.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 34.0% down from the top, 9.1 months from the start (2025-12-29) to the second bottom (2026-10-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 46.8 weeks, 2025-12-29 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-06, 2026-05-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 87 (first third = 100); -30.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 31.1% over 50 weeks (2025-12-26 → 2026-12-08) and has improved for 0 weeks since; still 31.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -10.4%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-05 | Second base forming for 23 sessions; pivot ₹237.01 is 9.4% above the last close ₹216.68 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs in base, rs recovery, rs outperform |
| Flat base | 2026-10-12 | Breakout on 2026-11-05 over the pivot ₹232.00 on volume +22.2% vs normal; last close ₹216.68, -6.6% from the pivot | no | clear uptrend, prior uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-06-15 | Breakout on 2026-07-13 over the pivot ₹260.79 on volume +218.8% vs normal; last close ₹216.68, -16.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |
| Flat base | 2026-02-11 | Breakout on 2026-04-16 over the pivot ₹268.00 on volume -19.6% vs normal; last close ₹216.68, -19.1% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery |
| Double bottom | 2025-10-27 | Breakout on 2025-12-31 over the pivot ₹314.60 on volume -67.1% vs normal; last close ₹216.68, -31.1% from the pivot | no | vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
