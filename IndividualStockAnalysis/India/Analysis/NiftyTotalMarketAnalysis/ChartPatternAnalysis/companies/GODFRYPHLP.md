# GODFRYPHLP — Godfrey Phillips India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 202 sessions; pivot ₹2,491.70 is 45.1% above the last close ₹1,717.00.** Does not qualify — fails clear uptrend, vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GODFRYPHLP.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -38.1%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-07-24 (30.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.54x the average day of the 10 weeks before them — heavier — week by week 5.12x → 0.67x → 0.77x (mixed), while the price went -4.5%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (270,079 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,383,148 | 5.12x | -0.9% |
| 2026-12-11 | 5 | 179,686 | 0.67x | -2.2% |
| 2026-12-15 (in progress) | 2 | 208,196 | 0.77x | -1.4% |
| **The 3 weeks** | 12 | 685,880 | **2.54x** | **-4.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,717.00 | ₹2,938.00 | ₹1,641.20 | 41.6% | ₹1,763.66 | ₹1,997.40 | 384,381 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹2,635.00 | 2026-02-19 | ₹2,635.00 |
| 1st bottom | 2026-03-23 | ₹1,832.10 |
| middle of the W | 2026-05-18 | ₹2,491.70 |
| 2nd bottom -3.4% | 2026-10-08 | ₹1,770.00 |
| Pivot | 2026-05-18 | ₹2,491.70 |
| Last close | 2026-12-15 | ₹1,717.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 33.2% under the year's high ₹3,947.00 (2025-09-16) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 63.5% from ₹1,611.85 (2025-02-12) to ₹2,635.00 (2026-02-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 5.9%; the stock's usual weekly range 9.9%); ranges 6.9%, 4.7%, 4.4%, 12.2%, 5.1%, 4.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 12.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 1 such down week(s) (2026-12-04) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 32.8% from the peak ₹2,635.00 (2026-02-19) to the low ₹1,770.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 32.8% against the Nifty 500's 12.6% over the same weeks: 2.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 9.8 months, 2026-02-19 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,770.00 (2026-10-08) is -3.4% against the first ₹1,832.10 (2026-03-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹2,491.70 (2026-05-18) is 5.4% below the peak ₹2,635.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹2,491.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 32.8% down from the top, 7.6 months from the start (2026-02-19) to the second bottom (2026-10-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 40.4 weeks, 2026-02-19 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-03-27, 2026-12-04); 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13, 2026-09-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 81 (first third = 100); -33.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 40.3% over 51 weeks (2025-12-26 → 2026-12-15) and has improved for 0 weeks since; still 40.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -23.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.4% over the base's last 6 weeks | ❌ **fail** |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
