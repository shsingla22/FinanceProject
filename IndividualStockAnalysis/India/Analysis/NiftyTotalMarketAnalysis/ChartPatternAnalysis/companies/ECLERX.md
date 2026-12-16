# ECLERX — eClerx Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-08-26 over the pivot ₹1,925.40 on volume -4.7% vs normal; last close ₹1,548.30, -19.6% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, vs market, base length, shakeout, upper half, no wedge, breakout volume, rs recovery.

**§11:** -19.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ECLERX.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -31.2%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-12-31 (19.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.45x the average day of the 10 weeks before them — lighter — week by week 0.56x → 0.40x → 0.31x (falling), while the price went +0.0%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (254,011 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 141,951 | 0.56x | +2.4% |
| 2026-12-11 | 5 | 102,552 | 0.40x | -1.5% |
| 2026-12-15 (in progress) | 2 | 79,204 | 0.31x | -0.9% |
| **The 3 weeks** | 12 | 115,076 | **0.45x** | **+0.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,548.30 | ₹2,497.50 | ₹1,320.00 | 38.0% | ₹1,628.44 | ₹1,697.18 | 238,288 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹2,025.00 | 2026-07-17 | ₹2,025.00 |
| 1st bottom | 2026-07-27 | ₹1,735.00 |
| middle of the W | 2026-07-30 | ₹1,994.60 |
| 2nd bottom -0.1% | 2026-08-11 | ₹1,733.00 |
| Pivot | 2026-08-14 | ₹1,925.40 |
| Breakout | 2026-08-26 | ₹1,944.00 |
| Last close | 2026-12-15 | ₹1,548.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.9% under the year's high ₹2,497.50 (2026-02-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 53.4% from ₹1,320.00 (2026-06-30) to ₹2,025.00 (2026-07-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 10.1%, 6.5%, 9.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 37.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.4% from the peak ₹2,025.00 (2026-07-17) to the low ₹1,733.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.4% against the Nifty 500's 1.9% over the same weeks: 7.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.3 months, 2026-07-17 to 2026-08-26 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,733.00 (2026-08-11) is -0.1% against the first ₹1,735.00 (2026-07-27) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,994.60 (2026-07-30) is 1.5% below the peak ₹2,025.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹1,925.40 (2026-08-14) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-08-14 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,773.90 on 2026-08-18, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 30.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,773.90 against the base's midpoint ₹1,879.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,773.90 against the 10-week average ₹1,709.18 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.9% from the pivot ₹1,925.40 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | -4.7% against the 50-day average on 2026-08-26 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,944.00, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.4% down from the top, 0.8 months from the start (2026-07-17) to the second bottom (2026-08-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-07-17 to 2026-08-25 — a square box (4–7 weeks, 14.4% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-17), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 96 (first third = 100); -6.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 40.8% over 21 weeks (2026-02-01 → 2026-06-25) and has improved for 9 weeks since; still 22.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-25: the stock +3.1%, the Nifty 500 -0.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-12-03 | Breakout on 2026-02-03 over the pivot ₹2,472.95 on volume +29.7% vs normal; last close ₹1,548.30, -37.4% from the pivot — since fallen below the base's last low | no | vs market, base length, second bottom, upper half, above 10wk, handle drop, breakout volume |
| Base on top of base | 2025-12-23 | Breakout on 2026-02-03 over the pivot ₹2,472.95 on volume +29.7% vs normal; last close ₹1,548.30, -37.4% from the pivot — since fallen below the base's last low | no | on top, breakout volume |
| Cup with handle | 2025-12-03 | Breakout on 2025-12-23 over the pivot ₹2,337.00 on volume -47.6% vs normal; last close ₹1,548.30, -33.7% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
