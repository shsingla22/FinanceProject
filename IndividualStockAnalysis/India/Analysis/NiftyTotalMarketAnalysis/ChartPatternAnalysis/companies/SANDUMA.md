# SANDUMA — Sandur Manganese & Iron Ores Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 95 sessions; pivot ₹187.61 is 19.6% above the last close ₹156.86.** Does not qualify — fails clear uptrend, vs market, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SANDUMA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -20.1%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-09-07 (3.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.16x the average day of the 10 weeks before them — about the same — week by week 1.83x → 0.68x → 0.69x (mixed), while the price went -3.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (809,277 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,478,225 | 1.83x | -0.7% |
| 2026-12-11 | 5 | 554,302 | 0.68x | -0.9% |
| 2026-12-15 (in progress) | 2 | 557,350 | 0.69x | -1.5% |
| **The 3 weeks** | 12 | 939,778 | **1.16x** | **-3.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹156.86 | ₹273.00 | ₹153.30 | 42.5% | ₹166.27 | ₹189.49 | 900,230 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹218.25 | 2026-07-30 | ₹218.25 |
| 1st bottom | 2026-10-23 | ₹153.30 |
| middle of the W | 2026-11-12 | ₹187.61 |
| 2nd bottom +2.7% | 2026-11-30 | ₹157.42 |
| Pivot | 2026-11-12 | ₹187.61 |
| Last close | 2026-12-15 | ₹156.86 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.1% under the year's high ₹273.00 (2026-01-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 54.4% from ₹141.37 (2025-08-28) to ₹218.25 (2026-07-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 3 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 5.3%, 3.6%, 3.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 63.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-12-04) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 29.8% from the peak ₹218.25 (2026-07-30) to the low ₹153.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.8% against the Nifty 500's 10.0% over the same weeks: 3.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.5 months, 2026-07-30 to 2026-12-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹157.42 (2026-11-30) is +2.7% against the first ₹153.30 (2026-10-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹187.61 (2026-11-12) is 14.0% below the peak ₹218.25 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹187.61 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 29.8% down from the top, 4.0 months from the start (2026-07-30) to the second bottom (2026-11-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 19.0 weeks, 2026-07-30 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 81 (first third = 100); -28.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 41.0% over 50 weeks (2026-01-02 → 2026-12-15) and has improved for 0 weeks since; still 41.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -26.9%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -15.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 23 sessions; pivot ₹187.61 is 19.6% above the last close ₹156.86 | no | clear uptrend, prior uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-10-15 | Breakout on 2025-12-24 over the pivot ₹227.80 on volume +658.3% vs normal; last close ₹156.86, -31.1% from the pivot | no | vs market, base length, three bottoms |
| Flat base | 2025-10-15 | Breakout on 2025-12-24 over the pivot ₹237.88 on volume +658.3% vs normal; last close ₹156.86, -34.1% from the pivot — since fallen below the base's last low | no | flat depth, three bottoms |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
