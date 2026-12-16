# BANARISUG — BANNARI AMMAN SUGARS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 43 sessions; pivot ₹3,508.80 is 11.8% above the last close ₹3,137.20.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BANARISUG.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 898). It ranks 898 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -12.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-05-28 (23.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.58x the average day of the 10 weeks before them — lighter — week by week 0.83x → 0.37x → 0.50x (mixed), while the price went +0.6%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,084 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 900 | 0.83x | +0.1% |
| 2026-12-11 | 5 | 397 | 0.37x | -0.1% |
| 2026-12-15 (in progress) | 2 | 540 | 0.50x | +0.7% |
| **The 3 weeks** | 12 | 630 | **0.58x** | **+0.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,137.20 | ₹4,338.00 | ₹3,061.30 | 27.7% | ₹3,153.12 | ₹3,409.58 | 974 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹3,562.90 | 2026-10-14 | ₹3,562.90 |
| 1st bottom | 2026-10-27 | ₹3,116.20 |
| middle of the W | 2026-11-04 | ₹3,508.80 |
| 2nd bottom -1.8% | 2026-11-09 | ₹3,061.30 |
| Pivot | 2026-11-04 | ₹3,508.80 |
| Last close | 2026-12-15 | ₹3,137.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.9% under the year's high ₹4,338.00 (2026-08-20) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.5% from ₹3,196.50 (2026-09-16) to ₹3,562.90 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 1.9%; the stock's usual weekly range 3.1%); ranges 4.6%, 4.2%, 5.3%, 3.1%, 2.7%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 24.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.1% from the peak ₹3,562.90 (2026-10-14) to the low ₹3,061.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.1% against the Nifty 500's 3.8% over the same weeks: 3.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.0 months, 2026-10-14 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹3,061.30 (2026-11-09) is -1.8% against the first ₹3,116.20 (2026-10-27) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹3,508.80 (2026-11-04) is 1.5% below the peak ₹3,562.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹3,508.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.1% down from the top, 0.9 months from the start (2026-10-14) to the second bottom (2026-11-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.6 weeks, 2026-10-14 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 90 (first third = 100); -13.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.0% over 36 weeks (2026-04-02 → 2026-12-11) and has improved for 1 weeks since; still 26.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -14.0%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-14 | Flat base forming for 43 sessions; pivot ₹3,562.90 is 13.6% above the last close ₹3,137.20 | no | clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-08-20 | Second base forming for 80 sessions; pivot ₹4,338.00 is 38.3% above the last close ₹3,137.20 | no | clear uptrend, prior uptrend, short advance, on top, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-03-04 | Breakout on 2026-08-20 over the pivot ₹3,799.20 on volume +13023.5% vs normal; last close ₹3,137.20, -17.4% from the pivot | no | clear uptrend, prior uptrend, second bottom, rs in base, rs recovery |
| Flat base | 2026-06-15 | Breakout on 2026-08-20 over the pivot ₹3,721.00 on volume +13023.5% vs normal; last close ₹3,137.20, -15.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rs in base, rs recovery |
| Base on top of base | 2026-04-30 | Breakout on 2026-08-20 over the pivot ₹3,799.20 on volume +13023.5% vs normal; last close ₹3,137.20, -17.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, on top, market new lows, rs in base, rs recovery |
| Cup with handle | 2026-06-15 | Breakout on 2026-08-18 over the pivot ₹3,543.10 on volume +146.2% vs normal; last close ₹3,137.20, -11.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-06-15 | Breakout on 2026-08-18 over the pivot ₹3,543.10 on volume +146.2% vs normal; last close ₹3,137.20, -11.5% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-02-06 | Breakout on 2026-04-30 over the pivot ₹3,711.00 on volume +282.2% vs normal; last close ₹3,137.20, -15.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, shakeout, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
