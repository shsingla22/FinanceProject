# BAJAJELEC — Bajaj Electricals Ltd

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 150 sessions; pivot ₹407.50 is 44.9% above the last close ₹281.30.** Does not qualify — fails clear uptrend, vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BAJAJELEC.png)

**The market around it.** It ranks 945 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -41.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-11-02 (19.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.14x the average day of the 10 weeks before them — lighter — week by week 0.15x → 0.14x → 0.13x (falling), while the price went +0.4%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (550,541 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 85,051 | 0.15x | +0.2% |
| 2026-12-04 | 5 | 75,672 | 0.14x | -0.5% |
| 2026-12-08 (in progress) | 2 | 70,273 | 0.13x | +0.7% |
| **The 3 weeks** | 11 | 78,101 | **0.14x** | **+0.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹281.30 | ₹490.00 | ₹263.25 | 42.6% | ₹282.48 | ₹314.17 | 518,998 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹432.55 | 2026-05-05 | ₹432.55 |
| 1st bottom | 2026-06-11 | ₹301.00 |
| middle of the W | 2026-08-06 | ₹407.50 |
| 2nd bottom -4.0% | 2026-10-08 | ₹289.05 |
| Pivot | 2026-08-06 | ₹407.50 |
| Last close | 2026-12-08 | ₹281.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 39.2% under the year's high ₹711.00 (2025-07-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 31.1% from ₹330.00 (2026-03-30) to ₹432.55 (2026-05-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 5.7%, 5.3%, 3.8%, 3.3%, 2.8%, 2.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 7.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 1 such down week(s) (2026-10-30) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 33.2% from the peak ₹432.55 (2026-05-05) to the low ₹289.05 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.2% against the Nifty 500's 9.2% over the same weeks: 3.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.1 months, 2026-05-05 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹289.05 (2026-10-08) is -4.0% against the first ₹301.00 (2026-06-11) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹407.50 (2026-08-06) is 5.8% below the peak ₹432.55 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹407.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 33.2% down from the top, 5.1 months from the start (2026-05-05) to the second bottom (2026-10-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 30.0 weeks, 2026-05-05 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-30); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-05-29, 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 83 (first third = 100); -34.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 42.9% over 50 weeks (2025-12-26 → 2026-12-08) and has improved for 0 weeks since; still 42.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -8.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-07 | Breakout on 2026-08-04 over the pivot ₹345.15 on volume +597.1% vs normal; last close ₹281.30, -18.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |
| Flat base | 2026-03-12 | Breakout on 2026-05-05 over the pivot ₹411.50 on volume +84.3% vs normal; last close ₹281.30, -31.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, sideways, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
