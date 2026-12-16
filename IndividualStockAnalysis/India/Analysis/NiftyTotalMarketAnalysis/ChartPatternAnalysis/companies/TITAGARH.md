# TITAGARH — Titagarh Rail Systems Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-09-04 over the pivot ₹869.90 on volume +652.4% vs normal; last close ₹712.30, -18.1% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, vs market, base length, shakeout, upper half, above 10wk, rs in base, rs recovery.

**§11:** -18.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TITAGARH.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -8.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2008-04-21 (18.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.78x the average day of the 10 weeks before them — about the same — week by week 1.03x → 0.69x → 0.38x (falling), while the price went -5.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (782,295 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 809,284 | 1.03x | -1.5% |
| 2026-12-11 | 5 | 542,801 | 0.69x | -2.3% |
| 2026-12-15 (in progress) | 2 | 295,218 | 0.38x | -1.5% |
| **The 3 weeks** | 12 | 612,572 | **0.78x** | **-5.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹712.30 | ₹971.00 | ₹568.70 | 26.6% | ₹715.83 | ₹800.79 | 793,485 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹971.00 | 2026-06-18 | ₹971.00 |
| 1st bottom | 2026-07-08 | ₹813.70 |
| middle of the W | 2026-07-15 | ₹889.80 |
| 2nd bottom -2.7% | 2026-07-24 | ₹792.00 |
| Pivot | 2026-08-13 | ₹869.90 |
| Breakout | 2026-09-04 | ₹871.85 |
| Last close | 2026-12-15 | ₹712.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 70.7% from ₹568.70 (2026-03-30) to ₹971.00 (2026-06-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 3.9%, 5.3%, 5.3%, 6.1%, 5.0%, 9.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 49.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.4% from the peak ₹971.00 (2026-06-18) to the low ₹792.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.4% against the Nifty 500's 2.2% over the same weeks: 8.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.6 months, 2026-06-18 to 2026-09-04 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹792.00 (2026-07-24) is -2.7% against the first ₹813.70 (2026-07-08) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹889.80 (2026-07-15) is 8.4% below the peak ₹971.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹869.90 (2026-08-13) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-08-13 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹812.70 on 2026-08-17, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 46.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹812.70 against the base's midpoint ₹881.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹812.70 against the 10-week average ₹852.82 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.6% from the pivot ₹869.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +652.4% against the 50-day average on 2026-09-04 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹871.85, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.4% down from the top, 1.2 months from the start (2026-06-18) to the second bottom (2026-07-24) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.0 weeks, 2026-06-18 to 2026-09-03 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-10), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 94 (first third = 100); -8.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.3% over 27 weeks (2025-09-19 → 2026-03-27) and has improved for 23 weeks since; still 10.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-03: the stock +20.4%, the Nifty 500 +0.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-05 | Breakout on 2026-06-16 over the pivot ₹890.65 on volume -16.0% vs normal; last close ₹712.30, -20.0% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
