# AAVAS — Aavas Financiers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 265 sessions; pivot ₹1,544.90 is 47.0% above the last close ₹1,050.70.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, wide loose, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/AAVAS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -30.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-10-08 (8.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.89x the average day of the 10 weeks before them — heavier — week by week 2.09x → 2.05x → 1.09x (falling), while the price went -5.1%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (185,533 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 387,836 | 2.09x | +0.8% |
| 2026-12-04 | 5 | 379,805 | 2.05x | -4.3% |
| 2026-12-08 (in progress) | 2 | 201,326 | 1.09x | -1.6% |
| **The 3 weeks** | 11 | 350,275 | **1.89x** | **-5.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,050.70 | ₹1,574.90 | ₹1,047.00 | 33.3% | ₹1,117.44 | ₹1,285.14 | 225,976 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,771.90 | 2025-11-13 | ₹1,771.90 |
| 1st bottom | 2026-03-23 | ₹1,060.40 |
| middle of the W | 2026-07-22 | ₹1,544.90 |
| 2nd bottom -0.5% | 2026-10-30 | ₹1,055.30 |
| Pivot | 2026-07-22 | ₹1,544.90 |
| Last close | 2026-12-08 | ₹1,050.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.7% under the year's high ₹2,234.00 (2025-04-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.8% from ₹1,516.90 (2025-08-29) to ₹1,771.90 (2025-11-13) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.6%); ranges 8.6%, 4.1%, 4.6%, 6.3%, 5.7%, 3.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 30.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 3 such down week(s) (2026-11-13, 2026-11-20, 2026-12-04) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 40.4% from the peak ₹1,771.90 (2025-11-13) to the low ₹1,055.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 40.4% against the Nifty 500's 14.8% over the same weeks: 2.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 12.8 months, 2025-11-13 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,055.30 (2026-10-30) is -0.5% against the first ₹1,060.40 (2026-03-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,544.90 (2026-07-22) is 12.8% below the peak ₹1,771.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,544.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 40.4% down from the top, 11.5 months from the start (2025-11-13) to the second bottom (2026-10-30) — too deep and too long | ❌ **fail** |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 53.0 weeks, 2025-11-13 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2025-12-05, 2026-01-16); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-06, 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 86 (first third = 100); -39.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 33.8% over 22 weeks (2026-07-10 → 2026-12-08) and has improved for 0 weeks since; still 33.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -16.6%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 19 sessions; pivot ₹1,161.80 is 10.6% above the last close ₹1,050.70 | no | clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-05-06 | Breakout on 2026-06-30 over the pivot ₹1,501.00 on volume -27.6% vs normal; last close ₹1,050.70, -30.0% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, breakout volume, rs recovery |
| Double bottom | 2026-05-06 | Breakout on 2026-06-17 over the pivot ₹1,416.70 on volume +6.2% vs normal; last close ₹1,050.70, -25.8% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
