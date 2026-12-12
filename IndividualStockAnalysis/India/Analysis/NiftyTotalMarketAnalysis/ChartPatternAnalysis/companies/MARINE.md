# MARINE — MARINE ELECTRICAL (I) LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 43 sessions; pivot ₹485.00 is 3.6% above the last close ₹468.25.** Does not qualify — fails vs market, base length, rs recovery.

![weekly chart with the general market](../charts/MARINE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 778). It ranks 778 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +111.1%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-12-02 (6.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹150.86 on 2026-03-30, with the Nifty 500 in a correction, and is +210.4% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.63x the average day of the 10 weeks before them — lighter — week by week 0.52x → 0.59x → 0.93x (rising), while the price went +15.6%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,755,087 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 907,436 | 0.52x | +8.5% |
| 2026-12-04 | 5 | 1,044,156 | 0.59x | +0.5% |
| 2026-12-08 (in progress) | 2 | 1,634,880 | 0.93x | +6.1% |
| **The 3 weeks** | 11 | 1,101,844 | **0.63x** | **+15.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹468.25 | ₹490.85 | ₹150.86 | 4.6% | ₹426.16 | ₹355.47 | 1,345,591 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹490.85 | 2026-10-07 | ₹490.85 |
| 1st bottom | 2026-10-23 | ₹385.10 |
| middle of the W | 2026-11-05 | ₹485.00 |
| 2nd bottom -2.1% | 2026-11-06 | ₹376.85 |
| Pivot | 2026-11-05 | ₹485.00 |
| Last close | 2026-12-08 | ₹468.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 225.4% from ₹150.86 (2026-03-30) to ₹490.85 (2026-10-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 6.5%; the stock's usual weekly range 10.8%); ranges 26.9%, 14.2%, 8.6%, 12.4%, 10.4%, 7.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 61.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.2% from the peak ₹490.85 (2026-10-07) to the low ₹376.85 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.2% against the Nifty 500's 3.8% over the same weeks: 6.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.0 months, 2026-10-07 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹376.85 (2026-11-06) is -2.1% against the first ₹385.10 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹485.00 (2026-11-05) is 1.2% below the peak ₹490.85 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹485.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.2% down from the top, 1.0 months from the start (2026-10-07) to the second bottom (2026-11-06) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.6 weeks, 2026-10-07 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 97 (first third = 100); -7.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.3% over 6 weeks (2026-10-09 → 2026-11-20) and has improved for 3 weeks since; still 7.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +101.9%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-03 | Breakout on 2026-10-05 over the pivot ₹446.90 on volume +238.0% vs normal; last close ₹468.25, +4.8% from the pivot | no | vs market, rounded, base length, shakeout, upper half, no wedge, consolidation |
| Base on top of base | 2026-08-13 | Breakout on 2026-08-28 over the pivot ₹395.00 on volume +154.0% vs normal; last close ₹468.25, +18.5% from the pivot | no | short advance, second length, market new lows, consolidation |
| Flat base | 2026-05-29 | Breakout on 2026-08-04 over the pivot ₹297.90 on volume +225.2% vs normal; last close ₹468.25, +57.2% from the pivot | no | flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
