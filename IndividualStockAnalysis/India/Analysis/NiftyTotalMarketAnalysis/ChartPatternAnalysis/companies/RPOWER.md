# RPOWER — Reliance Power Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 24 sessions; pivot ₹18.55 is 14.9% above the last close ₹16.14.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/RPOWER.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -54.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2008-02-11 (18.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.68x the average day of the 10 weeks before them — lighter — week by week 0.95x → 0.46x → 0.58x (mixed), while the price went -5.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (28,195,394 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 26,746,758 | 0.95x | +1.9% |
| 2026-12-11 | 5 | 12,961,644 | 0.46x | -5.6% |
| 2026-12-15 (in progress) | 2 | 16,481,407 | 0.58x | -1.9% |
| **The 3 weeks** | 12 | 19,292,069 | **0.68x** | **-5.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹16.14 | ₹39.39 | ₹15.98 | 59.0% | ₹17.51 | ₹21.65 | 27,141,805 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹20.00 | 2026-11-11 | ₹20.00 |
| 1st bottom | 2026-11-25 | ₹16.97 |
| middle of the W | 2026-12-01 | ₹18.55 |
| 2nd bottom -5.6% | 2026-12-15 | ₹16.02 |
| Pivot | 2026-12-01 | ₹18.55 |
| Last close | 2026-12-15 | ₹16.14 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 53.9% under the year's high ₹43.37 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 25.2% from ₹15.98 (2026-10-23) to ₹20.00 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 41.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 19.9% from the peak ₹20.00 (2026-11-11) to the low ₹16.02 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.9% against the Nifty 500's 1.4% over the same weeks: 14.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-11 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹16.02 (2026-12-15) is -5.6% against the first ₹16.97 (2026-11-25) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹18.55 (2026-12-01) is 7.3% below the peak ₹20.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹18.55 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.9% down from the top, 1.1 months from the start (2026-11-11) to the second bottom (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-11-11 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 89 (first third = 100); -14.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 56.6% over 51 weeks (2025-12-26 → 2026-12-15) and has improved for 0 weeks since; still 56.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -39.4%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -16.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 24 sessions; pivot ₹20.00 is 23.9% above the last close ₹16.14 | no | clear uptrend, prior uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
