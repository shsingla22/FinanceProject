# ORCHPHARMA — ORCHID PHARMA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-07-09 over the pivot ₹1,029.90 on volume +295.2% vs normal; last close ₹1,116.95, +8.5% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, consolidation.

**§11:** +8.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ORCHPHARMA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 807). It ranks 807 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +33.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-11-02 (6.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹480.00 on 2026-03-30, with the Nifty 500 in a correction, and is +132.7% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.42x the average day of the 10 weeks before them — heavier — week by week 1.09x → 1.77x → 1.36x (mixed), while the price went +12.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (122,292 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 133,195 | 1.09x | +9.4% |
| 2026-12-11 | 5 | 215,984 | 1.77x | +2.7% |
| 2026-12-15 (in progress) | 2 | 166,783 | 1.36x | +0.2% |
| **The 3 weeks** | 12 | 173,288 | **1.42x** | **+12.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,116.95 | ₹1,182.75 | ₹480.00 | 5.6% | ₹961.17 | ₹970.16 | 119,076 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,094.00 | 2026-06-16 | ₹1,094.00 |
| 1st bottom | 2026-06-22 | ₹950.00 |
| middle of the W | 2026-06-24 | ₹1,029.90 |
| 2nd bottom -3.5% | 2026-07-07 | ₹916.75 |
| Pivot | 2026-06-24 | ₹1,029.90 |
| Breakout | 2026-07-09 | ₹1,050.95 |
| Last close | 2026-12-15 | ₹1,116.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 127.9% from ₹480.00 (2026-03-30) to ₹1,094.00 (2026-06-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 5.1%; the stock's usual weekly range 8.6%); ranges 15.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-03) traded 20.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-10); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.2% from the peak ₹1,094.00 (2026-06-16) to the low ₹916.75 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.2% against the Nifty 500's 1.1% over the same weeks: 14.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-06-16 to 2026-07-09 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹916.75 (2026-07-07) is -3.5% against the first ₹950.00 (2026-06-22) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,029.90 (2026-06-24) is 5.9% below the peak ₹1,094.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,029.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +295.2% against the 50-day average on 2026-07-09 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,050.95, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.2% down from the top, 0.7 months from the start (2026-06-16) to the second bottom (2026-07-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-06-16 to 2026-07-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-06-19), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 104 (first third = 100); +3.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-07-08) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-08: the stock +32.1%, the Nifty 500 -4.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +25.1% over the base's last 6 weeks | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
