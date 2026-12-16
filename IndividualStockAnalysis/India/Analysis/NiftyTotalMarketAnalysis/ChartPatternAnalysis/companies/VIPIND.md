# VIPIND — V.I.P. Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-06-01 over the pivot ₹314.00 on volume +5375.4% vs normal; last close ₹228.69, -27.2% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform.

**§11:** -27.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/VIPIND.png)

**The market around it.** It ranks 897 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -35.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-03-02 (21.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.26x the average day of the 10 weeks before them — heavier — week by week 1.21x → 1.35x → 1.16x (mixed), while the price went -8.0%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (331,734 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 400,055 | 1.21x | -2.5% |
| 2026-12-11 | 5 | 448,222 | 1.35x | -6.1% |
| 2026-12-15 (in progress) | 2 | 384,612 | 1.16x | +0.5% |
| **The 3 weeks** | 12 | 417,551 | **1.26x** | **-8.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹228.69 | ₹435.00 | ₹222.56 | 47.4% | ₹246.38 | ₹284.49 | 368,821 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹332.50 | 2026-05-07 | ₹332.50 |
| 1st bottom | 2026-05-14 | ₹285.85 |
| middle of the W | 2026-05-25 | ₹314.00 |
| 2nd bottom +2.4% | 2026-05-29 | ₹292.60 |
| Pivot | 2026-05-25 | ₹314.00 |
| Breakout | 2026-06-01 | ₹332.30 |
| Last close | 2026-12-15 | ₹228.69 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.5% under the year's high ₹492.30 (2025-07-15) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.9% from ₹292.05 (2026-04-30) to ₹332.50 (2026-05-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-15) traded 62.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-22); 1 such down week(s) (2026-05-29) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.0% from the peak ₹332.50 (2026-05-07) to the low ₹285.85 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.0% against the Nifty 500's 3.9% over the same weeks: 3.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-05-07 to 2026-06-01 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹292.60 (2026-05-29) is +2.4% against the first ₹285.85 (2026-05-14) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹314.00 (2026-05-25) is 5.6% below the peak ₹332.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹314.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +5375.4% against the 50-day average on 2026-06-01 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹332.30, +5.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.0% down from the top, 0.7 months from the start (2026-05-07) to the second bottom (2026-05-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-05-07 to 2026-05-29 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-05-29); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-05-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 99 (first third = 100); -1.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 35.3% over 41 weeks (2025-07-18 → 2026-04-30) and has improved for 4 weeks since; still 34.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-05-29: the stock -21.2%, the Nifty 500 -4.8% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2025-12-24 | Breakout on 2026-02-10 over the pivot ₹390.70 on volume -77.4% vs normal; last close ₹228.69, -41.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
