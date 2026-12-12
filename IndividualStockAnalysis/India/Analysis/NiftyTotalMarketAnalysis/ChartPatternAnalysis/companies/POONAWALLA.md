# POONAWALLA — Poonawalla Fincorp Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-09-18 over the pivot ₹476.35 on volume +486.4% vs normal; last close ₹504.95, +6.0% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery.

**§11:** +6.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/POONAWALLA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +6.2%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-04-27 (22.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.60x the average day of the 10 weeks before them — lighter — week by week 0.57x → 0.59x → 0.65x (rising), while the price went -2.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,214,449 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,837,802 | 0.57x | -4.5% |
| 2026-12-04 | 5 | 1,897,670 | 0.59x | +0.2% |
| 2026-12-08 (in progress) | 2 | 2,100,537 | 0.65x | +1.8% |
| **The 3 weeks** | 11 | 1,912,785 | **0.60x** | **-2.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹504.95 | ₹532.30 | ₹361.20 | 5.1% | ₹474.06 | ₹458.19 | 3,132,176 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹511.90 | 2026-08-14 | ₹511.90 |
| 1st bottom | 2026-09-01 | ₹454.90 |
| middle of the W | 2026-09-04 | ₹476.35 |
| 2nd bottom -5.9% | 2026-09-16 | ₹428.10 |
| Pivot | 2026-09-04 | ₹476.35 |
| Breakout | 2026-09-18 | ₹479.40 |
| Last close | 2026-12-08 | ₹504.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.3% under the year's high ₹570.40 (2025-10-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.7% from ₹361.20 (2026-03-30) to ₹511.90 (2026-08-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 13.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 68.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.4% from the peak ₹511.90 (2026-08-14) to the low ₹428.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.4% against the Nifty 500's 4.8% over the same weeks: 3.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-08-14 to 2026-09-18 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹428.10 (2026-09-16) is -5.9% against the first ₹454.90 (2026-09-01) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹476.35 (2026-09-04) is 6.9% below the peak ₹511.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹476.35 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +486.4% against the 50-day average on 2026-09-18 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹479.40, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.4% down from the top, 1.1 months from the start (2026-08-14) to the second bottom (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-08-14 to 2026-09-17 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 92 (first third = 100); -9.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.8% over 34 weeks (2025-10-03 → 2026-05-29) and has improved for 16 weeks since; still 16.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-17: the stock +6.0%, the Nifty 500 +5.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-13 | Breakout on 2026-08-06 over the pivot ₹489.00 on volume +67.1% vs normal; last close ₹504.95, +3.3% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs recovery |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-13 over the pivot ₹480.90 on volume -55.7% vs normal; last close ₹504.95, +5.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout, breakout volume, rs recovery |
| Cup with handle | 2026-02-11 | Breakout on 2026-07-06 over the pivot ₹468.30 on volume +34.0% vs normal; last close ₹504.95, +7.8% from the pivot | no | clear uptrend, rounded, handle length, upper half, above 10wk, no wedge, handle drop, breakout volume, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-02-11 | Breakout on 2026-07-06 over the pivot ₹468.30 on volume +34.0% vs normal; last close ₹504.95, +7.8% from the pivot | no | clear uptrend, second bottom, breakout volume, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-12-01 | Breakout on 2025-12-29 over the pivot ₹473.10 on volume -50.4% vs normal; last close ₹504.95, +6.7% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
