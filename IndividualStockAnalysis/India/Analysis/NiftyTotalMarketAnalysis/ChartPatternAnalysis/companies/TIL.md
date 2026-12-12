# TIL — TIL LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-09-18 over the pivot ₹255.30 on volume -87.3% vs normal; last close ₹223.26, -12.5% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, breakout volume, rs recovery.

**§11:** -12.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,175). It ranks 1,175 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -21.2%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-09-27 (31.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.52x the average day of the 10 weeks before them — heavier — week by week 1.41x → 1.74x → 1.22x (mixed), while the price went +8.9%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (68,112 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 95,730 | 1.41x | +3.6% |
| 2026-12-04 | 5 | 118,474 | 1.74x | +6.7% |
| 2026-12-08 (in progress) | 2 | 82,972 | 1.22x | -1.5% |
| **The 3 weeks** | 11 | 103,748 | **1.52x** | **+8.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹223.26 | ₹300.20 | ₹161.25 | 25.6% | ₹214.41 | ₹221.47 | 73,147 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹271.94 | 2026-07-30 | ₹271.94 |
| 1st bottom | 2026-08-11 | ₹223.00 |
| middle of the W | 2026-08-24 | ₹255.30 |
| 2nd bottom +1.8% | 2026-09-02 | ₹227.10 |
| Pivot | 2026-08-24 | ₹255.30 |
| Breakout | 2026-09-18 | ₹257.51 |
| Last close | 2026-12-08 | ₹223.26 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.4% under the year's high ₹385.00 (2025-07-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 68.6% from ₹161.25 (2026-03-30) to ₹271.94 (2026-07-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.8%; the stock's usual weekly range 9.6%); ranges 11.9%, 9.2%, 9.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 5.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.0% from the peak ₹271.94 (2026-07-30) to the low ₹223.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.0% against the Nifty 500's 0.5% over the same weeks: 35.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.6 months, 2026-07-30 to 2026-09-18 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹227.10 (2026-09-02) is +1.8% against the first ₹223.00 (2026-08-11) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹255.30 (2026-08-24) is 6.1% below the peak ₹271.94 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹255.30 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | -87.3% against the 50-day average on 2026-09-18 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹257.51, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.0% down from the top, 1.1 months from the start (2026-07-30) to the second bottom (2026-09-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.0 weeks, 2026-07-30 to 2026-09-17 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-31), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 109 (first third = 100); +2.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 45.7% over 35 weeks (2025-10-03 → 2026-06-05) and has improved for 15 weeks since; still 23.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-17: the stock +23.2%, the Nifty 500 +5.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +12.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-19 | Breakout on 2026-07-29 over the pivot ₹239.40 on volume +19535.4% vs normal; last close ₹223.26, -6.7% from the pivot | no | clear uptrend, vs market, upper half, no wedge, handle drop, rs recovery |
| Base on top of base | 2026-06-19 | Breakout on 2026-07-29 over the pivot ₹239.40 on volume +19535.4% vs normal; last close ₹223.26, -6.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, consolidation, rs recovery |
| Cup with handle | 2026-06-22 | Breakout on 2026-07-28 over the pivot ₹232.34 on volume +424.8% vs normal; last close ₹223.26, -3.9% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-06-22 | Breakout on 2026-07-28 over the pivot ₹232.34 on volume +424.8% vs normal; last close ₹223.26, -3.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-04-15 | Breakout on 2026-06-18 over the pivot ₹205.00 on volume +330.7% vs normal; last close ₹223.26, +8.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
