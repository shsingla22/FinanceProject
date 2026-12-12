# UEL — UJAAS ENERGY LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 85 sessions; pivot ₹245.80 is 56.5% above the last close ₹157.03.** Does not qualify — fails vs market, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/UEL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 759). It ranks 759 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +52.8%, Nifty 500 +6.0%, Nifty Microcap 250 +6.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-04-16 (2.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.43x the average day of the 10 weeks before them — lighter — week by week 0.33x → 0.26x → 0.67x (mixed), while the price went -8.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (27,817 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 9,269 | 0.33x | -1.8% |
| 2026-12-04 | 5 | 7,120 | 0.26x | -2.5% |
| 2026-12-11 | 5 | 18,750 | 0.67x | -4.4% |
| **The 3 weeks** | 14 | 11,888 | **0.43x** | **-8.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹157.03 | ₹284.20 | ₹92.32 | 44.8% | ₹178.78 | ₹172.04 | 21,460 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹284.20 | 2026-08-11 | ₹284.20 |
| 1st bottom | 2026-08-26 | ₹157.10 |
| middle of the W | 2026-09-07 | ₹245.80 |
| 2nd bottom -3.7% | 2026-12-08 | ₹151.21 |
| Pivot | 2026-09-07 | ₹245.80 |
| Last close | 2026-12-11 | ₹157.03 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 340.7% from ₹64.48 (2024-08-07) to ₹284.20 (2026-08-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 5.7%; the stock's usual weekly range 9.5%); ranges 10.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 25.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 46.8% from the peak ₹284.20 (2026-08-11) to the low ₹151.21 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 46.8% against the Nifty 500's 9.5% over the same weeks: 4.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.0 months, 2026-08-11 to 2026-12-11 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹151.21 (2026-12-08) is -3.7% against the first ₹157.10 (2026-08-26) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹245.80 (2026-09-07) is 13.5% below the peak ₹284.20 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹245.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 46.8% down from the top, 3.9 months from the start (2026-08-11) to the second bottom (2026-12-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.0 weeks, 2026-08-11 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-08-21, 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 79 (first third = 100); -34.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 40.4% over 18 weeks (2026-08-07 → 2026-12-11) and has improved for 0 weeks since; still 40.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +9.4%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -23.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-07 | Right side of the W forming for 66 sessions; pivot ₹233.60 is 48.8% above the last close ₹157.03 | no | clear uptrend, vs market, second bottom, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-06-11 | Breakout on 2026-07-31 over the pivot ₹137.85 on volume +2847.6% vs normal; last close ₹157.03, +13.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
