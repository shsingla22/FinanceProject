# GAEL — Gujarat Ambuja Exports Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-07-30 over the pivot ₹168.15 on volume +329.1% vs normal; last close ₹134.43, -20.1% from the pivot.** Does not qualify — fails vs market, base length, rs in base.

**§11:** -20.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/GAEL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +18.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-10-11 (26.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.53x the average day of the 10 weeks before them — lighter — week by week 0.39x → 0.53x → 0.81x (rising), while the price went -7.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (805,872 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 315,349 | 0.39x | -2.9% |
| 2026-12-04 | 5 | 425,213 | 0.53x | -4.6% |
| 2026-12-08 (in progress) | 2 | 654,605 | 0.81x | +0.0% |
| **The 3 weeks** | 11 | 426,970 | **0.53x** | **-7.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹134.43 | ₹184.99 | ₹111.60 | 27.3% | ₹148.38 | ₹157.28 | 735,486 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹177.92 | 2026-05-11 | ₹177.92 |
| 1st bottom | 2026-05-18 | ₹157.05 |
| middle of the W | 2026-05-21 | ₹168.15 |
| 2nd bottom -3.9% | 2026-06-02 | ₹151.00 |
| Pivot | 2026-05-21 | ₹168.15 |
| Breakout | 2026-07-30 | ₹172.59 |
| Last close | 2026-12-08 | ₹134.43 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 75.8% from ₹101.20 (2025-10-14) to ₹177.92 (2026-05-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 4.5%, 6.1%, 7.3%, 6.5%, 10.0%, 15.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-05) traded 42.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-24, 2026-07-31); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.1% from the peak ₹177.92 (2026-05-11) to the low ₹151.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.1% against the Nifty 500's 2.3% over the same weeks: 6.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.6 months, 2026-05-11 to 2026-07-30 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹151.00 (2026-06-02) is -3.9% against the first ₹157.05 (2026-05-18) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹168.15 (2026-05-21) is 5.5% below the peak ₹177.92 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹168.15 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +329.1% against the 50-day average on 2026-07-30 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹172.59, +2.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.1% down from the top, 0.7 months from the start (2026-05-11) to the second bottom (2026-06-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.2 weeks, 2026-05-11 to 2026-07-29 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-05-22, 2026-07-10), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 94 (first third = 100); -2.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.6% under its 52-week high (2026-05-15) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-29: the stock +17.4%, the Nifty 500 +1.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-13 | Breakout on 2026-05-07 over the pivot ₹161.00 on volume +179.8% vs normal; last close ₹134.43, -16.5% from the pivot — since fallen below the base's last low | no | second length, market new lows, consolidation |
| Flat base | 2026-02-23 | Breakout on 2026-04-09 over the pivot ₹149.11 on volume +157.6% vs normal; last close ₹134.43, -9.8% from the pivot | no | flat depth |
| Cup with handle | 2026-02-23 | Breakout on 2026-04-01 over the pivot ₹138.00 on volume -14.4% vs normal; last close ₹134.43, -2.6% from the pivot | no | rounded, base length, upper half, above 10wk, breakout volume, consolidation |
| Ascending base | 2026-01-05 | Breakout on 2026-02-20 over the pivot ₹143.80 on volume +83.8% vs normal; last close ₹134.43, -6.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, three pullbacks, higher lows, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
