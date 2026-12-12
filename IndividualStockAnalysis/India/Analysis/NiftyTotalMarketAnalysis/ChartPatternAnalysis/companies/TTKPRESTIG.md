# TTKPRESTIG — TTK PRESTIGE LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 92 sessions; pivot ₹630.00 is 23.0% above the last close ₹512.15.** Does not qualify — fails clear uptrend, vs market, middle, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TTKPRESTIG.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 695). Its size segment is the Nifty Microcap 250. Over the last year: the stock -20.2%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1999-12-22 (27.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 4.55x the average day of the 10 weeks before them — heavier — week by week 0.42x → 2.86x → 17.05x (rising), while the price went -5.1%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (244,140 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 102,895 | 0.42x | -1.8% |
| 2026-12-04 | 5 | 698,592 | 2.86x | -5.6% |
| 2026-12-08 (in progress) | 2 | 4,162,674 | 17.05x | +2.3% |
| **The 3 weeks** | 11 | 1,111,808 | **4.55x** | **-5.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹512.15 | ₹742.90 | ₹423.00 | 31.1% | ₹531.76 | ₹561.68 | 463,682 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹742.90 | 2026-07-28 | ₹742.90 |
| 1st bottom | 2026-10-01 | ₹497.00 |
| middle of the W | 2026-11-06 | ₹630.00 |
| 2nd bottom -1.5% | 2026-12-07 | ₹489.70 |
| Pivot | 2026-11-06 | ₹630.00 |
| Last close | 2026-12-08 | ₹512.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.7% under the year's high ₹771.20 (2025-10-28); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 75.6% from ₹423.00 (2026-03-30) to ₹742.90 (2026-07-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 5.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 34.1% from the peak ₹742.90 (2026-07-28) to the low ₹489.70 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 34.1% against the Nifty 500's 10.0% over the same weeks: 3.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.4 months, 2026-07-28 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹489.70 (2026-12-07) is -1.5% against the first ₹497.00 (2026-10-01) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹630.00 (2026-11-06) is 15.2% below the peak ₹742.90 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹630.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 34.1% down from the top, 4.3 months from the start (2026-07-28) to the second bottom (2026-12-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 18.4 weeks, 2026-07-28 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-04); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 90 (first third = 100); -22.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.8% over 20 weeks (2026-07-17 → 2026-12-04) and has improved for 1 weeks since; still 26.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -1.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-10-28 | Breakout on 2026-07-28 over the pivot ₹686.00 on volume +8593.5% vs normal; last close ₹512.15, -25.3% from the pivot — since fallen below the base's last low | no | clear uptrend, saucer shallow, rounded, vs market |
| Double bottom | 2025-10-28 | Breakout on 2026-06-30 over the pivot ₹613.50 on volume +51.7% vs normal; last close ₹512.15, -16.5% from the pivot | no | clear uptrend, vs market, base length, second bottom, middle, rs recovery, rs outperform |
| Flat base | 2026-05-12 | Breakout on 2026-06-30 over the pivot ₹602.70 on volume +51.7% vs normal; last close ₹512.15, -15.0% from the pivot | no | clear uptrend, flat depth, rs recovery, rs outperform |
| Cup with handle | 2026-05-12 | Breakout on 2026-06-29 over the pivot ₹579.50 on volume -3.6% vs normal; last close ₹512.15, -11.6% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-05-12 | Breakout on 2026-06-22 over the pivot ₹554.70 on volume -63.0% vs normal; last close ₹512.15, -7.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, shakeout, upper half, no wedge, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
