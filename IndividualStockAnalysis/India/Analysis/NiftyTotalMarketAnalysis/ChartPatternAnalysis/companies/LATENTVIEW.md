# LATENTVIEW — Latent View Analytics Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-05-19 over the pivot ₹322.10 on volume +188.3% vs normal; last close ₹194.78, -39.5% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, rs recovery, rs outperform.

**§11:** -39.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/LATENTVIEW.png)

**The market around it.** It ranks 831 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -61.2%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-11-23 (5.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.74x the average day of the 10 weeks before them — lighter — week by week 0.52x → 1.08x → 0.46x (mixed), while the price went -0.3%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (717,578 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 371,708 | 0.52x | -1.1% |
| 2026-12-11 | 5 | 772,112 | 1.08x | +2.9% |
| 2026-12-15 (in progress) | 2 | 333,240 | 0.46x | -2.1% |
| **The 3 weeks** | 12 | 532,132 | **0.74x** | **-0.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹194.78 | ₹505.00 | ₹183.00 | 61.4% | ₹206.66 | ₹257.45 | 724,852 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹323.65 | 2026-04-16 | ₹323.65 |
| 1st bottom | 2026-04-24 | ₹286.50 |
| middle of the W | 2026-05-08 | ₹322.10 |
| 2nd bottom -3.2% | 2026-05-14 | ₹277.30 |
| Pivot | 2026-05-08 | ₹322.10 |
| Breakout | 2026-05-19 | ₹325.25 |
| Last close | 2026-12-15 | ₹194.78 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 37.5% under the year's high ₹517.50 (2025-12-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.5% from ₹248.00 (2026-03-23) to ₹323.65 (2026-04-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 12.9%, 14.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-30) traded 23.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.3% from the peak ₹323.65 (2026-04-16) to the low ₹277.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.3% against the Nifty 500's 3.9% over the same weeks: 3.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-04-16 to 2026-05-19 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹277.30 (2026-05-14) is -3.2% against the first ₹286.50 (2026-04-24) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹322.10 (2026-05-08) is 0.5% below the peak ₹323.65 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹322.10 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +188.3% against the 50-day average on 2026-05-19 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹325.25, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.3% down from the top, 0.9 months from the start (2026-04-16) to the second bottom (2026-05-14) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-04-16 to 2026-05-18 — a square box (4–7 weeks, 14.3% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-04-17, 2026-05-15), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 104 (first third = 100); +1.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 40.6% over 15 weeks (2025-12-12 → 2026-03-27) and has improved for 8 weeks since; still 34.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-05-18: the stock -36.4%, the Nifty 500 -5.2% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-04-16 | Breakout on 2026-05-19 over the pivot ₹323.65 on volume +188.3% vs normal; last close ₹194.78, -39.8% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
