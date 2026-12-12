# RAYMONDLSL — Raymond Lifestyle Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 18 sessions; pivot ₹576.00 is 6.3% above the last close ₹541.95.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/RAYMONDLSL.png)

**The market around it.** It ranks 905 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -47.6%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-09-05 (2.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.46x the average day of the 10 weeks before them — lighter — week by week 0.43x → 0.39x → 0.55x (mixed), while the price went -2.1%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (255,498 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 110,870 | 0.43x | +0.8% |
| 2026-12-04 | 5 | 100,205 | 0.39x | -3.1% |
| 2026-12-11 | 5 | 139,536 | 0.55x | +0.1% |
| **The 3 weeks** | 14 | 117,299 | **0.46x** | **-2.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹541.95 | ₹1,210.00 | ₹472.50 | 55.2% | ₹545.20 | ₹663.91 | 199,403 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹578.60 | 2026-11-17 | ₹578.60 |
| 1st bottom | 2026-11-26 | ₹540.50 |
| middle of the W | 2026-11-30 | ₹576.00 |
| 2nd bottom -4.6% | 2026-12-10 | ₹515.55 |
| Pivot | 2026-11-30 | ₹576.00 |
| Last close | 2026-12-11 | ₹541.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 52.2% under the year's high ₹1,210.00 (2025-12-10) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 22.5% from ₹472.50 (2026-10-30) to ₹578.60 (2026-11-17) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 6.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 113.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.9% from the peak ₹578.60 (2026-11-17) to the low ₹515.55 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.9% against the Nifty 500's 1.4% over the same weeks: 7.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-11-17 to 2026-12-11 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹515.55 (2026-12-10) is -4.6% against the first ₹540.50 (2026-11-26) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹576.00 (2026-11-30) is 0.4% below the peak ₹578.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹576.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.9% down from the top, 0.8 months from the start (2026-11-17) to the second bottom (2026-12-10) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-17 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 97 (first third = 100); -2.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 51.2% over 45 weeks (2025-12-19 → 2026-10-30) and has improved for 6 weeks since; still 50.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -29.6%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-17 | Flat base forming for 18 sessions; pivot ₹578.60 is 6.8% above the last close ₹541.95 | no | clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
