# GNA — GNA AXLES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 51 sessions; pivot ₹604.15 is 13.7% above the last close ₹531.45.** Does not qualify — fails vs market, base length, second bottom, rs in base, rs recovery.

![weekly chart with the general market](../charts/GNA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,071). It ranks 1,071 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +67.0%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-09-26 (10.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.27x the average day of the 10 weeks before them — lighter — week by week 0.21x → 0.36x → 0.14x (mixed), while the price went -0.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (624,783 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 133,532 | 0.21x | -1.9% |
| 2026-12-04 | 5 | 225,672 | 0.36x | +4.6% |
| 2026-12-08 (in progress) | 2 | 87,788 | 0.14x | -2.7% |
| **The 3 weeks** | 11 | 167,097 | **0.27x** | **-0.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹531.45 | ₹648.00 | ₹295.00 | 18.0% | ₹542.42 | ₹511.95 | 326,955 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹648.00 | 2026-09-24 | ₹648.00 |
| 1st bottom | 2026-10-23 | ₹495.00 |
| middle of the W | 2026-11-12 | ₹604.15 |
| 2nd bottom +2.6% | 2026-11-30 | ₹508.05 |
| Pivot | 2026-11-12 | ₹604.15 |
| Last close | 2026-12-08 | ₹531.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 119.7% from ₹295.00 (2025-12-30) to ₹648.00 (2026-09-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 9.7%, 4.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 26.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.6% from the peak ₹648.00 (2026-09-24) to the low ₹495.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.6% against the Nifty 500's 5.2% over the same weeks: 4.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-09-24 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹508.05 (2026-11-30) is +2.6% against the first ₹495.00 (2026-10-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹604.15 (2026-11-12) is 6.8% below the peak ₹648.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹604.15 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.6% down from the top, 2.2 months from the start (2026-09-24) to the second bottom (2026-11-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.2 weeks, 2026-09-24 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 86 (first third = 100); -19.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.2% over 9 weeks (2026-09-25 → 2026-11-27) and has improved for 2 weeks since; still 19.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +43.1%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-28 | Flat base forming for 29 sessions; pivot ₹604.15 is 13.7% above the last close ₹531.45 | no | flat depth, rs recovery |
| Base on top of base | 2026-09-24 | Second base forming for 51 sessions; pivot ₹648.00 is 21.9% above the last close ₹531.45 | no | on top, rs in base, rs recovery |
| Base on top of base | 2026-07-16 | Breakout on 2026-09-24 over the pivot ₹601.65 on volume +1071.7% vs normal; last close ₹531.45, -11.7% from the pivot (the same base also meets the flat base rules) | no | short advance |
| Cup with handle | 2026-07-16 | Breakout on 2026-09-23 over the pivot ₹592.00 on volume +514.2% vs normal; last close ₹531.45, -10.2% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| Double bottom | 2026-08-18 | Breakout on 2026-09-21 over the pivot ₹564.00 on volume -48.8% vs normal; last close ₹531.45, -5.8% from the pivot | no | vs market, base length, breakout volume |
| Base on top of base | 2026-02-06 | Breakout on 2026-07-13 over the pivot ₹482.00 on volume +506.5% vs normal; last close ₹531.45, +10.3% from the pivot | no | clear uptrend, on top, heavy selling, three bottoms |
| Double bottom | 2026-02-09 | Breakout on 2026-07-02 over the pivot ₹467.00 on volume +127.0% vs normal; last close ₹531.45, +13.8% from the pivot | no | second bottom, heavy selling |
| Base on top of base | 2026-01-07 | Breakout on 2026-02-03 over the pivot ₹390.00 on volume +512.0% vs normal; last close ₹531.45, +36.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, consolidation |
| Double bottom | 2025-09-24 | Breakout on 2026-01-05 over the pivot ₹331.00 on volume +1774.0% vs normal; last close ₹531.45, +60.6% from the pivot (2 other bases of the same kind, from 2025-07-24, 2025-08-20, broke out the same day) | no | clear uptrend, prior uptrend, depth, vs market, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Base on top of base | 2025-07-18 | Breakout on 2026-01-05 over the pivot ₹342.30 on volume +1774.0% vs normal; last close ₹531.45, +55.3% from the pivot | no | clear uptrend, prior uptrend, on top, market new lows, three bottoms, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
