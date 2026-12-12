# PRICOLLTD — Pricol Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 75 sessions; pivot ₹758.00 is 19.8% above the last close ₹632.60.** Does not qualify — fails vs market, rs in base, rs recovery.

![weekly chart with the general market](../charts/PRICOLLTD.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +1.2%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-02-10 (9.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.60x the average day of the 10 weeks before them — lighter — week by week 0.70x → 0.59x → 0.42x (falling), while the price went -0.4%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (746,154 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 524,862 | 0.70x | -5.0% |
| 2026-12-04 | 5 | 439,053 | 0.59x | +3.0% |
| 2026-12-08 (in progress) | 2 | 311,706 | 0.42x | +1.8% |
| **The 3 weeks** | 11 | 447,102 | **0.60x** | **-0.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹632.60 | ₹823.00 | ₹508.95 | 23.1% | ₹657.72 | ₹667.62 | 756,242 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹823.00 | 2026-08-20 | ₹823.00 |
| 1st bottom | 2026-10-23 | ₹611.90 |
| middle of the W | 2026-11-13 | ₹758.00 |
| 2nd bottom -2.2% | 2026-11-16 | ₹598.30 |
| Pivot | 2026-11-13 | ₹758.00 |
| Last close | 2026-12-08 | ₹632.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 96.4% from ₹418.95 (2025-08-12) to ₹823.00 (2026-08-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 17.4%, 7.4%, 4.0%, 3.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 22.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 27.3% from the peak ₹823.00 (2026-08-20) to the low ₹598.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.3% against the Nifty 500's 9.2% over the same weeks: 3.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.6 months, 2026-08-20 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹598.30 (2026-11-16) is -2.2% against the first ₹611.90 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹758.00 (2026-11-13) is 7.9% below the peak ₹823.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹758.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 27.3% down from the top, 2.9 months from the start (2026-08-20) to the second bottom (2026-11-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.0 weeks, 2026-08-20 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-20); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09, 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 81 (first third = 100); -23.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.6% over 14 weeks (2026-08-21 → 2026-11-27) and has improved for 2 weeks since; still 23.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +14.6%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-17 | Second base forming for 78 sessions; pivot ₹823.00 is 30.1% above the last close ₹632.60 | no | short advance, rs in base, rs recovery |
| Cup with handle | 2026-02-16 | Breakout on 2026-07-27 over the pivot ₹644.30 on volume +53.1% vs normal; last close ₹632.60, -1.8% from the pivot | no | handle length, upper half, above 10wk, no wedge, handle drop, heavy selling |
| Flat base | 2026-05-15 | Breakout on 2026-07-27 over the pivot ₹644.30 on volume +53.1% vs normal; last close ₹632.60, -1.8% from the pivot | no | flat depth, sideways |
| Base on top of base | 2026-07-02 | Breakout on 2026-07-27 over the pivot ₹639.00 on volume +53.1% vs normal; last close ₹632.60, -1.0% from the pivot | no | second length, market new lows, consolidation |
| Cup with handle | 2026-05-15 | Breakout on 2026-06-24 over the pivot ₹588.10 on volume +55.2% vs normal; last close ₹632.60, +7.6% from the pivot | no | vs market, base length, upper half, above 10wk, no wedge, consolidation, rs in base, rs outperform |
| Ascending base | 2025-07-09 | Breakout on 2026-02-11 over the pivot ₹593.85 on volume +202.6% vs normal; last close ₹632.60, +6.5% from the pivot | no | clear uptrend, prior uptrend, market pullbacks |
| Cup with handle | 2025-11-20 | Breakout on 2026-01-02 over the pivot ₹677.90 on volume -24.3% vs normal; last close ₹632.60, -6.7% from the pivot | no | vs market, base length, upper half, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
