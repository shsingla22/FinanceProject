# BAJAJELEC — Bajaj Electricals Ltd

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 155 sessions; pivot ₹407.50 is 54.9% above the last close ₹263.10.** Does not qualify — fails clear uptrend, vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BAJAJELEC.png)

**The market around it.** It ranks 945 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -44.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-11-02 (19.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.19x the average day of the 10 weeks before them — lighter — week by week 0.14x → 0.14x → 0.42x (rising), while the price went -6.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (548,956 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 75,672 | 0.14x | -0.5% |
| 2026-12-11 | 5 | 78,257 | 0.14x | -1.1% |
| 2026-12-15 (in progress) | 2 | 230,190 | 0.42x | -4.8% |
| **The 3 weeks** | 12 | 102,502 | **0.19x** | **-6.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹263.10 | ₹490.00 | ₹261.00 | 46.3% | ₹278.49 | ₹311.57 | 515,865 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹432.55 | 2026-05-05 | ₹432.55 |
| 1st bottom | 2026-06-11 | ₹301.00 |
| middle of the W | 2026-08-06 | ₹407.50 |
| 2nd bottom -4.0% | 2026-10-08 | ₹289.05 |
| Pivot | 2026-08-06 | ₹407.50 |
| Last close | 2026-12-15 | ₹263.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 39.2% under the year's high ₹711.00 (2025-07-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 31.1% from ₹330.00 (2026-03-30) to ₹432.55 (2026-05-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 5.3%, 3.8%, 3.3%, 2.8%, 3.9%, 6.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 17.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 1 such down week(s) (2026-10-30) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 33.2% from the peak ₹432.55 (2026-05-05) to the low ₹289.05 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.2% against the Nifty 500's 9.2% over the same weeks: 3.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.4 months, 2026-05-05 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹289.05 (2026-10-08) is -4.0% against the first ₹301.00 (2026-06-11) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹407.50 (2026-08-06) is 5.8% below the peak ₹432.55 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹407.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 33.2% down from the top, 5.1 months from the start (2026-05-05) to the second bottom (2026-10-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 31.0 weeks, 2026-05-05 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-30); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-05-29, 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 82 (first third = 100); -38.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 46.4% over 51 weeks (2025-12-26 → 2026-12-15) and has improved for 0 weeks since; still 46.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -17.9%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-07 | Breakout on 2026-08-04 over the pivot ₹345.15 on volume +597.1% vs normal; last close ₹263.10, -23.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |
| Flat base | 2026-03-12 | Breakout on 2026-05-05 over the pivot ₹411.50 on volume +84.3% vs normal; last close ₹263.10, -36.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, sideways, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
