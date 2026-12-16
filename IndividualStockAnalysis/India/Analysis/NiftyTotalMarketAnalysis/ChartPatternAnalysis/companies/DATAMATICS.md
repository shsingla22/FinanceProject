# DATAMATICS — Datamatics Global Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-07-10 over the pivot ₹884.00 on volume +214.0% vs normal; last close ₹673.05, -23.9% from the pivot.** Does not qualify — fails vs market, base length, second bottom.

**§11:** -23.9% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/DATAMATICS.png)

**The market around it.** It ranks 857 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -18.1%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-05-07 (22.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.68x the average day of the 10 weeks before them — lighter — week by week 0.70x → 0.61x → 0.78x (mixed), while the price went -5.0%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (79,527 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 55,903 | 0.70x | -1.2% |
| 2026-12-11 | 5 | 48,216 | 0.61x | +0.7% |
| 2026-12-15 (in progress) | 2 | 62,342 | 0.78x | -4.6% |
| **The 3 weeks** | 12 | 53,773 | **0.68x** | **-5.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹673.05 | ₹918.00 | ₹632.00 | 26.7% | ₹714.38 | ₹776.20 | 63,194 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,010.00 | 2025-10-31 | ₹1,010.00 |
| 1st bottom | 2026-01-29 | ₹635.60 |
| middle of the W | 2026-02-19 | ₹884.00 |
| 2nd bottom +2.6% | 2026-03-09 | ₹652.00 |
| Pivot | 2026-02-19 | ₹884.00 |
| Breakout | 2026-07-10 | ₹900.45 |
| Last close | 2026-12-15 | ₹673.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.8% under the year's high ₹1,120.00 (2025-08-07); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 96.1% from ₹515.05 (2024-11-21) to ₹1,010.00 (2025-10-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 8.9%, 6.2%, 4.2%, 3.2%, 9.4%, 12.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-13) traded 26.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 6 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-08, 2026-05-22, 2026-06-05, 2026-07-10); 1 such down week(s) (2026-02-27) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 37.1% from the peak ₹1,010.00 (2025-10-31) to the low ₹635.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 37.1% against the Nifty 500's 5.8% over the same weeks: 6.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 8.3 months, 2025-10-31 to 2026-07-10 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹652.00 (2026-03-09) is +2.6% against the first ₹635.60 (2026-01-29) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹884.00 (2026-02-19) is 12.5% below the peak ₹1,010.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹884.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +214.0% against the 50-day average on 2026-07-10 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹900.45, +1.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 37.1% down from the top, 4.2 months from the start (2025-10-31) to the second bottom (2026-03-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 33.8 weeks, 2025-10-31 to 2026-07-09 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 4 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-01-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 100 (first third = 100); -5.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 36.5% over 21 weeks (2025-08-29 → 2026-01-23) and has improved for 24 weeks since; still 16.8% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-09: the stock +8.9%, the Nifty 500 -3.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +10.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-02 | Breakout on 2026-07-10 over the pivot ₹890.00 on volume +214.0% vs normal; last close ₹673.05, -24.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-02-19 | Breakout on 2026-06-02 over the pivot ₹831.30 on volume +206.7% vs normal; last close ₹673.05, -19.0% from the pivot — since fallen below the base's last low | no | clear uptrend, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-02 over the pivot ₹831.30 on volume +206.7% vs normal; last close ₹673.05, -19.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-02-19 | Breakout on 2026-05-06 over the pivot ₹768.50 on volume +20.2% vs normal; last close ₹673.05, -12.4% from the pivot — since fallen below the base's last low | no | clear uptrend, base length, upper half, above 10wk, breakout volume, rs in base, rs recovery, rs outperform |
| Cup with handle | 2025-12-23 | Breakout on 2026-02-19 over the pivot ₹809.90 on volume +10805.5% vs normal; last close ₹673.05, -16.9% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk, handle drop, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
