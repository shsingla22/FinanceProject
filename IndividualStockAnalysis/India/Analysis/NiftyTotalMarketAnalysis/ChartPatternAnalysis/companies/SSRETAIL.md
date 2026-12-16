# SSRETAIL — SS RETAIL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 56 sessions; pivot ₹830.00 is 27.0% above the last close ₹653.75.** Does not qualify — fails vs market, base length, second bottom, rs in base.

![weekly chart with the general market](../charts/SSRETAIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 805). It ranks 805 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -12.7%, Nifty 500 +5.5%, Nifty Microcap 250 -6.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-09-23 (0.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.03x the average day of the 10 weeks before them — lighter — week by week 0.03x → 0.02x → 0.03x (mixed), while the price went +0.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (7,271,567 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 246,065 | 0.03x | +0.3% |
| 2026-12-11 | 5 | 154,424 | 0.02x | -2.1% |
| 2026-12-15 (in progress) | 2 | 185,665 | 0.03x | +2.0% |
| **The 3 weeks** | 12 | 197,815 | **0.03x** | **+0.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹653.75 | ₹888.00 | ₹603.05 | 26.4% | ₹662.90 | — | 2,517,283 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹888.00 | 2026-09-24 | ₹888.00 |
| 1st bottom | 2026-10-06 | ₹665.50 |
| middle of the W | 2026-10-14 | ₹830.00 |
| 2nd bottom -5.8% | 2026-10-30 | ₹626.60 |
| Pivot | 2026-10-14 | ₹830.00 |
| Last close | 2026-12-15 | ₹653.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 1 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 1 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 1.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 29.4% from the peak ₹888.00 (2026-09-24) to the low ₹626.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.4% against the Nifty 500's 5.2% over the same weeks: 5.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.7 months, 2026-09-24 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹626.60 (2026-10-30) is -5.8% against the first ₹665.50 (2026-10-06) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹830.00 (2026-10-14) is 6.5% below the peak ₹888.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹830.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 29.4% down from the top, 1.2 months from the start (2026-09-24) to the second bottom (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.2 weeks, 2026-09-24 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 85 (first third = 100); -16.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 22 sessions; pivot ₹756.90 is 15.8% above the last close ₹653.75 | no | flat length, flat depth, consolidation, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
