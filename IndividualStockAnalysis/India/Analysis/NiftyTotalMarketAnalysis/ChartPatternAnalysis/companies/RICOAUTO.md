# RICOAUTO — RICO AUTO INDUSTRIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-07-27 over the pivot ₹142.45 on volume +12.8% vs normal; last close ₹90.45, -36.5% from the pivot.** Does not qualify — fails vs market, base length, second bottom, breakout volume, consolidation.

**§11:** -36.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/RICOAUTO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,222). It ranks 1,222 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -26.4%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-05-12 (23.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.55x the average day of the 10 weeks before them — lighter — week by week 0.63x → 0.55x → 0.39x (falling), while the price went -5.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (986,288 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 618,153 | 0.63x | -1.6% |
| 2026-12-04 | 5 | 542,336 | 0.55x | -3.3% |
| 2026-12-08 (in progress) | 2 | 381,694 | 0.39x | -1.0% |
| **The 3 weeks** | 11 | 540,698 | **0.55x** | **-5.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹90.45 | ₹157.99 | ₹88.80 | 42.8% | ₹100.51 | ₹122.15 | 916,893 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹157.00 | 2026-06-22 | ₹157.00 |
| 1st bottom | 2026-06-29 | ₹131.02 |
| middle of the W | 2026-07-02 | ₹142.45 |
| 2nd bottom -5.3% | 2026-07-17 | ₹124.02 |
| Pivot | 2026-07-02 | ₹142.45 |
| Breakout | 2026-07-27 | ₹145.59 |
| Last close | 2026-12-08 | ₹90.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 138.9% from ₹65.73 (2025-08-12) to ₹157.00 (2026-06-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 6.0%; the stock's usual weekly range 10.0%); ranges 7.2%, 11.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 54.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 21.0% from the peak ₹157.00 (2026-06-22) to the low ₹124.02 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.0% against the Nifty 500's 2.2% over the same weeks: 9.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-06-22 to 2026-07-27 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹124.02 (2026-07-17) is -5.3% against the first ₹131.02 (2026-06-29) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹142.45 (2026-07-02) is 9.3% below the peak ₹157.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹142.45 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +12.8% against the 50-day average on 2026-07-27 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹145.59, +2.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.0% down from the top, 0.8 months from the start (2026-06-22) to the second bottom (2026-07-17) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-06-22 to 2026-07-24 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-03), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 104 (first third = 100); +4.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.3% under its 52-week high (2026-06-19) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-24: the stock +15.7%, the Nifty 500 -2.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-08 | Breakout on 2026-06-04 over the pivot ₹126.60 on volume +2804.6% vs normal; last close ₹90.45, -28.6% from the pivot | no | vs market, base length, second bottom, consolidation |
| Flat base | 2026-05-08 | Breakout on 2026-06-04 over the pivot ₹128.45 on volume +2804.6% vs normal; last close ₹90.45, -29.6% from the pivot — since fallen below the base's last low | no | flat length, flat depth, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
