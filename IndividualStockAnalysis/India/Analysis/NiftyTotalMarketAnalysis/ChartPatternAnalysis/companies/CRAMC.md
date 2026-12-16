# CRAMC — Canara Robeco Asset Management Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 239 sessions; pivot ₹294.00 is 34.6% above the last close ₹218.39.** Does not qualify — fails vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/CRAMC.png)

**The market around it.** It ranks 874 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -21.5%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-10-16 (1.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.67x the average day of the 10 weeks before them — lighter — week by week 0.79x → 0.67x → 0.39x (falling), while the price went -4.4%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (346,726 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 273,069 | 0.79x | -4.3% |
| 2026-12-11 | 5 | 233,732 | 0.67x | +0.7% |
| 2026-12-15 (in progress) | 2 | 136,520 | 0.39x | -0.9% |
| **The 3 weeks** | 12 | 233,921 | **0.67x** | **-4.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹218.39 | ₹324.70 | ₹199.26 | 32.7% | ₹221.07 | ₹239.40 | 299,816 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹324.70 | 2025-12-29 | ₹324.70 |
| 1st bottom | 2026-03-09 | ₹214.20 |
| middle of the W | 2026-07-22 | ₹294.00 |
| 2nd bottom +0.8% | 2026-10-01 | ₹216.00 |
| Pivot | 2026-07-22 | ₹294.00 |
| Last close | 2026-12-15 | ₹218.39 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 49 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 49 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 5 tight week(s) of the last 6 (range ≤ 6.2%; the stock's usual weekly range 10.3%); ranges 5.9%, 4.2%, 3.2%, 7.4%, 4.4%, 2.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 31.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17, 2026-07-24, 2026-10-16); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 34.0% from the peak ₹324.70 (2025-12-29) to the low ₹214.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 34.0% against the Nifty 500's 8.5% over the same weeks: 4.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.5 months, 2025-12-29 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹216.00 (2026-10-01) is +0.8% against the first ₹214.20 (2026-03-09) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹294.00 (2026-07-22) is 9.5% below the peak ₹324.70 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹294.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 34.0% down from the top, 9.1 months from the start (2025-12-29) to the second bottom (2026-10-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 47.8 weeks, 2025-12-29 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-06, 2026-05-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 86 (first third = 100); -30.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.3% over 51 weeks (2025-12-26 → 2026-12-15) and has improved for 0 weeks since; still 30.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -15.0%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-05 | Second base forming for 28 sessions; pivot ₹237.01 is 8.5% above the last close ₹218.39 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs in base, rs recovery, rs outperform |
| Flat base | 2026-10-12 | Breakout on 2026-11-05 over the pivot ₹232.00 on volume +22.2% vs normal; last close ₹218.39, -5.9% from the pivot | no | clear uptrend, prior uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-06-15 | Breakout on 2026-07-13 over the pivot ₹260.79 on volume +218.8% vs normal; last close ₹218.39, -16.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |
| Flat base | 2026-02-11 | Breakout on 2026-04-16 over the pivot ₹268.00 on volume -19.6% vs normal; last close ₹218.39, -18.5% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery |
| Double bottom | 2025-10-27 | Breakout on 2025-12-31 over the pivot ₹314.60 on volume -67.1% vs normal; last close ₹218.39, -30.6% from the pivot | no | vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
