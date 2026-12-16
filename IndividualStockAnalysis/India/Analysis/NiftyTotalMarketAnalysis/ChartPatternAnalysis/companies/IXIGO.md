# IXIGO — Le Travenues Technology Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 241 sessions; pivot ₹223.70 is 30.4% above the last close ₹171.60.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, middle, wide loose, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/IXIGO.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -35.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-06-18 (2.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹136.35 on 2026-10-15, with the Nifty 500 in a correction, and is +25.9% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.57x the average day of the 10 weeks before them — lighter — week by week 0.14x → 0.16x → 2.69x (rising), while the price went +1.0%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,839,071 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 534,070 | 0.14x | -7.7% |
| 2026-12-11 | 5 | 632,430 | 0.16x | -0.4% |
| 2026-12-15 (in progress) | 2 | 10,318,168 | 2.69x | +9.9% |
| **The 3 weeks** | 12 | 2,205,737 | **0.57x** | **+1.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹171.60 | ₹274.10 | ₹136.35 | 37.4% | ₹158.70 | ₹170.83 | 3,965,865 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹274.10 | 2025-12-24 | ₹274.10 |
| 1st bottom | 2026-06-08 | ₹151.27 |
| middle of the W | 2026-07-06 | ₹223.70 |
| 2nd bottom +3.0% | 2026-09-02 | ₹155.76 |
| Pivot | 2026-07-06 | ₹223.70 |
| Last close | 2026-12-15 | ₹171.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.2% under the year's high ₹339.15 (2025-10-16) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 134.3% from ₹117.00 (2025-03-04) to ₹274.10 (2025-12-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.9%; the stock's usual weekly range 9.8%); ranges 4.7%, 9.8%, 8.9%, 9.1%, 6.5%, 11.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-15) traded 44.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-12, 2026-09-04, 2026-10-23); 1 such down week(s) (2026-10-16) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 44.8% from the peak ₹274.10 (2025-12-24) to the low ₹151.27 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 44.8% against the Nifty 500's 14.8% over the same weeks: 3.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.7 months, 2025-12-24 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹155.76 (2026-09-02) is +3.0% against the first ₹151.27 (2026-06-08) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹223.70 (2026-07-06) is 18.4% below the peak ₹274.10 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹223.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 44.8% down from the top, 8.3 months from the start (2025-12-24) to the second bottom (2026-09-02) — too deep and too long | ❌ **fail** |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 48.2 weeks, 2025-12-24 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-01-23); 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-02-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 81 (first third = 100); -34.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 41.3% over 44 weeks (2025-12-26 → 2026-10-30) and has improved for 7 weeks since; still 34.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -6.1%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-17 | Right side of the W forming for 20 sessions; pivot ₹179.30 is 4.5% above the last close ₹171.60 | no | clear uptrend, vs market, base length, second bottom, rs recovery, rs outperform |
| Base on top of base | 2026-11-17 | Second base forming for 20 sessions; pivot ₹179.57 is 4.6% above the last close ₹171.60 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |
| Flat base | 2026-10-19 | Breakout on 2026-11-17 over the pivot ₹170.17 on volume +109.0% vs normal; last close ₹171.60, +0.8% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, sideways, consolidation, rs recovery, rs outperform |
| Flat base | 2026-04-21 | Breakout on 2026-06-17 over the pivot ₹189.40 on volume +104.7% vs normal; last close ₹171.60, -9.4% from the pivot | no | clear uptrend, flat depth, rs recovery, rs outperform |
| Base on top of base | 2026-05-25 | Breakout on 2026-06-12 over the pivot ₹177.84 on volume +516.3% vs normal; last close ₹171.60, -3.5% from the pivot | no | clear uptrend, on top, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-04-21 | Breakout on 2026-05-22 over the pivot ₹168.32 on volume +697.5% vs normal; last close ₹171.60, +1.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
