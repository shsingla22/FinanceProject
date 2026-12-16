# ONEPOINT — ONE POINT ONE SOL LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-12-03 over the pivot ₹78.21 on volume -42.9% vs normal; last close ₹94.46, +20.8% from the pivot.** Does not qualify — fails vs market, base length, breakout volume, consolidation, rs recovery.

**§11 — the time to sell:** +20.8% above the pivot, its RS line at a 52-week high: "the time to sell is when the stock has advanced rapidly, is extended materially from its base and is showing high relative price strength".

![weekly chart with the general market](../charts/ONEPOINT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,211). It ranks 1,211 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +79.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-05-09 (7.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹40.58 on 2026-03-30, with the Nifty 500 in a correction, and is +132.8% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.87x the average day of the 10 weeks before them — about the same — week by week 0.83x → 0.81x → 1.13x (mixed), while the price went +26.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (4,058,924 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 3,370,114 | 0.83x | +6.3% |
| 2026-12-11 | 5 | 3,290,596 | 0.81x | +15.6% |
| 2026-12-15 (in progress) | 2 | 4,595,593 | 1.13x | +3.0% |
| **The 3 weeks** | 12 | 3,541,228 | **0.87x** | **+26.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹94.46 | ₹96.49 | ₹40.58 | 2.1% | ₹78.61 | ₹66.24 | 3,267,175 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹87.60 | 2026-10-14 | ₹87.60 |
| 1st bottom | 2026-10-26 | ₹67.23 |
| middle of the W | 2026-11-09 | ₹78.21 |
| 2nd bottom -0.2% | 2026-11-25 | ₹67.10 |
| Pivot | 2026-11-09 | ₹78.21 |
| Breakout | 2026-12-03 | ₹79.15 |
| Last close | 2026-12-15 | ₹94.46 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 115.9% from ₹40.58 (2026-03-30) to ₹87.60 (2026-10-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 11.1%, 12.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 32.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.4% from the peak ₹87.60 (2026-10-14) to the low ₹67.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.4% against the Nifty 500's 3.8% over the same weeks: 6.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.6 months, 2026-10-14 to 2026-12-03 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹67.10 (2026-11-25) is -0.2% against the first ₹67.23 (2026-10-26) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹78.21 (2026-11-09) is 10.7% below the peak ₹87.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹78.21 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | -42.9% against the 50-day average on 2026-12-03 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹79.15, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.4% down from the top, 1.4 months from the start (2026-10-14) to the second bottom (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.8 weeks, 2026-10-14 to 2026-12-02 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 89 then 92 (first third = 100); -15.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.1% over 5 weeks (2026-10-16 → 2026-11-20) and has improved for 2 weeks since; still 15.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-02: the stock +31.3%, the Nifty 500 +6.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-09 | Breakout on 2026-12-03 over the pivot ₹78.21 on volume -42.9% vs normal; last close ₹94.46, +20.8% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation, rs recovery |
| Cup with handle | 2026-08-13 | Breakout on 2026-09-22 over the pivot ₹61.38 on volume +496.5% vs normal; last close ₹94.46, +53.9% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-05-29 | Breakout on 2026-09-22 over the pivot ₹62.43 on volume +496.5% vs normal; last close ₹94.46, +51.3% from the pivot | no | vs market, second bottom, upper half, above 10wk, no wedge, handle drop |
| Ascending base | 2026-06-17 | Breakout on 2026-09-22 over the pivot ₹62.43 on volume +496.5% vs normal; last close ₹94.46, +51.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, three pullbacks, market pullbacks |
| Base on top of base | 2026-05-04 | Breakout on 2026-05-27 over the pivot ₹63.90 on volume +80.9% vs normal; last close ₹94.46, +47.8% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Cup with handle | 2026-01-19 | Breakout on 2026-05-04 over the pivot ₹56.65 on volume +135.0% vs normal; last close ₹94.46, +66.7% from the pivot | no | clear uptrend, rounded |
| Double bottom | 2025-05-20 | Breakout on 2026-05-04 over the pivot ₹56.65 on volume +135.0% vs normal; last close ₹94.46, +66.7% from the pivot | no | clear uptrend, vs market, base length, upper half, wide loose, heavy selling |
| Base on top of base | 2025-12-01 | Breakout on 2025-12-26 over the pivot ₹57.86 on volume +100.3% vs normal; last close ₹94.46, +63.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
