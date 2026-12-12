# NORTHARC — NORTHERN ARC CAPITAL LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 57 sessions; pivot ₹290.50 is 19.5% above the last close ₹243.00.** Does not qualify — fails vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/NORTHARC.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 850). It ranks 850 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -5.6%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-09-24 (2.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.61x the average day of the 10 weeks before them — lighter — week by week 0.70x → 0.47x → 0.68x (mixed), while the price went -12.9%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (876,682 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 609,519 | 0.70x | -1.5% |
| 2026-12-04 | 5 | 415,622 | 0.47x | -8.3% |
| 2026-12-11 | 5 | 592,140 | 0.68x | -3.5% |
| **The 3 weeks** | 14 | 534,063 | **0.61x** | **-12.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹243.00 | ₹334.00 | ₹206.00 | 27.3% | ₹267.80 | ₹285.74 | 697,653 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹324.55 | 2026-09-21 | ₹324.55 |
| 1st bottom | 2026-10-26 | ₹240.10 |
| middle of the W | 2026-11-12 | ₹290.50 |
| 2nd bottom -0.8% | 2026-12-11 | ₹238.20 |
| Pivot | 2026-11-12 | ₹290.50 |
| Last close | 2026-12-11 | ₹243.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 2.8% under the year's high ₹334.00 (2026-07-13); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 57.5% from ₹206.00 (2026-03-30) to ₹324.55 (2026-09-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 6.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 57.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.6% from the peak ₹324.55 (2026-09-21) to the low ₹238.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.6% against the Nifty 500's 6.6% over the same weeks: 4.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.7 months, 2026-09-21 to 2026-12-11 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹238.20 (2026-12-11) is -0.8% against the first ₹240.10 (2026-10-26) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹290.50 (2026-11-12) is 10.5% below the peak ₹324.55 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹290.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.6% down from the top, 2.7 months from the start (2026-09-21) to the second bottom (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.4 weeks, 2026-09-21 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 84 (first third = 100); -24.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.0% over 22 weeks (2026-07-10 → 2026-12-11) and has improved for 0 weeks since; still 28.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -12.5%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 21 sessions; pivot ₹290.50 is 19.5% above the last close ₹243.00 | no | clear uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-05-11 | Breakout on 2026-07-10 over the pivot ₹316.40 on volume +154.4% vs normal; last close ₹243.00, -23.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half |
| Flat base | 2026-05-11 | Breakout on 2026-07-10 over the pivot ₹321.70 on volume +154.4% vs normal; last close ₹243.00, -24.5% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth |
| Double bottom | 2026-05-11 | Breakout on 2026-07-02 over the pivot ₹305.00 on volume +51.0% vs normal; last close ₹243.00, -20.3% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Double bottom | 2025-11-03 | Breakout on 2026-01-22 over the pivot ₹273.20 on volume +341.7% vs normal; last close ₹243.00, -11.1% from the pivot (another base of the same kind, from 2025-10-06, broke out the same day) | no | depth, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
