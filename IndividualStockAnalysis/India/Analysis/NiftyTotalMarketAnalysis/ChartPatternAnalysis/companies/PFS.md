# PFS — PTC INDIA FIN SERV LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 249 sessions; pivot ₹33.50 is 41.8% above the last close ₹23.62.** Does not qualify — fails clear uptrend, prior uptrend, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/PFS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,243). It ranks 1,243 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -27.6%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-03-30 (15.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.09x the average day of the 10 weeks before them — lighter — week by week 0.10x → 0.10x → 0.07x (mixed), while the price went -4.1%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,546,161 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 243,782 | 0.10x | -1.9% |
| 2026-12-11 | 5 | 250,639 | 0.10x | -1.1% |
| 2026-12-15 (in progress) | 2 | 187,598 | 0.07x | -1.2% |
| **The 3 weeks** | 12 | 237,275 | **0.09x** | **-4.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹23.62 | ₹36.49 | ₹23.16 | 35.3% | ₹24.75 | ₹27.48 | 1,401,146 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹36.49 | 2025-12-12 | ₹36.49 |
| 1st bottom | 2026-03-30 | ₹23.85 |
| middle of the W | 2026-05-11 | ₹33.50 |
| 2nd bottom -2.9% | 2026-10-30 | ₹23.16 |
| Pivot | 2026-05-11 | ₹33.50 |
| Last close | 2026-12-15 | ₹23.62 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.5% under the year's high ₹45.92 (2024-12-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.1% from ₹29.41 (2025-03-03) to ₹36.49 (2025-12-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 4.6%, 7.6%, 3.7%, 4.1%, 3.1%, 2.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 7.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 36.5% from the peak ₹36.49 (2025-12-12) to the low ₹23.16 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 36.5% against the Nifty 500's 14.8% over the same weeks: 2.5x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 12.1 months, 2025-12-12 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹23.16 (2026-10-30) is -2.9% against the first ₹23.85 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹33.50 (2026-05-11) is 8.2% below the peak ₹36.49 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹33.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 36.5% down from the top, 10.6 months from the start (2025-12-12) to the second bottom (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 49.8 weeks, 2025-12-12 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-01-23); 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-20, 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 83 (first third = 100); -32.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.8% over 46 weeks (2026-02-01 → 2026-12-15) and has improved for 0 weeks since; still 32.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -23.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-12 | Right side of the W forming for 23 sessions; pivot ₹25.02 is 5.9% above the last close ₹23.62 | no | clear uptrend, prior uptrend, depth, vs market, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-12 | Flat base forming for 23 sessions; pivot ₹26.25 is 11.1% above the last close ₹23.62 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
