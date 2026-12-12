# RISHABH — RISHABH INSTRUMENTS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 64 sessions; pivot ₹728.80 is 31.5% above the last close ₹554.25.** Does not qualify — fails vs market, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/RISHABH.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,056). It ranks 1,056 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +35.4%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-09-11 (3.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.59x the average day of the 10 weeks before them — lighter — week by week 0.49x → 0.59x → 0.67x (rising), while the price went -9.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (207,800 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 102,092 | 0.49x | -2.0% |
| 2026-12-04 | 5 | 121,701 | 0.59x | -3.1% |
| 2026-12-11 | 5 | 139,322 | 0.67x | -4.3% |
| **The 3 weeks** | 14 | 122,391 | **0.59x** | **-9.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹554.25 | ₹852.00 | ₹315.00 | 34.9% | ₹623.35 | ₹636.27 | 189,647 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹852.00 | 2026-09-09 | ₹852.00 |
| 1st bottom | 2026-10-09 | ₹621.20 |
| middle of the W | 2026-10-21 | ₹728.80 |
| 2nd bottom -3.3% | 2026-11-04 | ₹601.00 |
| Pivot | 2026-10-21 | ₹728.80 |
| Last close | 2026-12-11 | ₹554.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 170.5% from ₹315.00 (2026-01-27) to ₹852.00 (2026-09-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.5%; the stock's usual weekly range 10.9%); ranges 9.4%, 6.4%, 9.5%, 6.8%, 7.3%, 7.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 33.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 29.5% from the peak ₹852.00 (2026-09-09) to the low ₹601.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.5% against the Nifty 500's 6.7% over the same weeks: 4.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.1 months, 2026-09-09 to 2026-12-11 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹601.00 (2026-11-04) is -3.3% against the first ₹621.20 (2026-10-09) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹728.80 (2026-10-21) is 14.5% below the peak ₹852.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹728.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 29.5% down from the top, 1.8 months from the start (2026-09-09) to the second bottom (2026-11-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.8 weeks, 2026-09-09 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 87 then 74 (first third = 100); -36.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 36.9% over 13 weeks (2026-09-11 → 2026-12-11) and has improved for 0 weeks since; still 36.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +3.3%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -19.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-17 | Breakout on 2026-09-02 over the pivot ₹729.85 on volume +263.3% vs normal; last close ₹554.25, -24.1% from the pivot — since fallen below the base's last low | no | second length, market new lows, consolidation |
| Double bottom | 2026-07-06 | Breakout on 2026-08-17 over the pivot ₹692.70 on volume +435.3% vs normal; last close ₹554.25, -20.0% from the pivot | no | vs market, base length |
| Base on top of base | 2026-07-02 | Breakout on 2026-08-17 over the pivot ₹692.80 on volume +435.3% vs normal; last close ₹554.25, -20.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Flat base | 2026-05-26 | Breakout on 2026-07-02 over the pivot ₹609.00 on volume +466.7% vs normal; last close ₹554.25, -9.0% from the pivot | no | flat depth, sideways |
| Base on top of base | 2026-04-22 | Breakout on 2026-05-08 over the pivot ₹515.00 on volume +262.0% vs normal; last close ₹554.25, +7.6% from the pivot | no | short advance, second length, market new lows, consolidation |
| Double bottom | 2026-02-18 | Breakout on 2026-04-08 over the pivot ₹412.00 on volume +97.3% vs normal; last close ₹554.25, +34.5% from the pivot | no | base length, second bottom, consolidation, rs recovery |
| Double bottom | 2025-11-19 | Breakout on 2026-01-01 over the pivot ₹419.40 on volume +245.6% vs normal; last close ₹554.25, +32.2% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, no wedge, handle drop, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
