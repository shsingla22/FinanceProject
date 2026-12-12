# GMRP&UI — GMR Power and Urban Infra Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 260 sessions; pivot ₹117.90 is 33.0% above the last close ₹88.67.** Does not qualify — fails base length, three bottoms, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GMRP_UI.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -23.5%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-03-23 (4.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.74x the average day of the 10 weeks before them — lighter — week by week 0.53x → 0.84x → 0.90x (rising), while the price went +0.8%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,348,369 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 721,116 | 0.53x | +0.3% |
| 2026-12-04 | 5 | 1,136,706 | 0.84x | -2.0% |
| 2026-12-08 (in progress) | 2 | 1,209,274 | 0.90x | +2.7% |
| **The 3 weeks** | 11 | 998,777 | **0.74x** | **+0.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹88.67 | ₹123.00 | ₹85.28 | 27.9% | ₹92.14 | ₹97.22 | 1,172,203 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹136.30 | 2025-11-20 | ₹136.30 |
| 1st bottom | 2026-03-30 | ₹89.00 |
| middle of the W | 2026-05-21 | ₹117.90 |
| 2nd bottom -2.5% | 2026-09-02 | ₹86.80 |
| Pivot | 2026-05-21 | ₹117.90 |
| Last close | 2026-12-08 | ₹88.67 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.3% under the year's high ₹141.01 (2025-04-22); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 52.5% from ₹89.36 (2025-03-03) to ₹136.30 (2025-11-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 6.2%; the stock's usual weekly range 10.3%); ranges 6.9%, 5.5%, 6.6%, 4.6%, 5.7%, 4.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 27.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04, 2026-09-25, 2026-10-16); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 36.3% from the peak ₹136.30 (2025-11-20) to the low ₹86.80 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 36.3% against the Nifty 500's 14.8% over the same weeks: 2.5x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 12.6 months, 2025-11-20 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹86.80 (2026-09-02) is -2.5% against the first ₹89.00 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹117.90 (2026-05-21) is 13.5% below the peak ₹136.30 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹117.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 36.3% down from the top, 9.4 months from the start (2025-11-20) to the second bottom (2026-09-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 52.0 weeks, 2025-11-20 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 4 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 3 bottom(s) in the lowest quarter of the base (weeks to 2026-01-16, 2026-03-27, 2026-06-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 86 (first third = 100); -31.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.9% over 40 weeks (2026-02-27 → 2026-12-04) and has improved for 1 weeks since; still 29.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -15.9%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-30 | Second base forming for 47 sessions; pivot ₹106.84 is 20.5% above the last close ₹88.67 | no | clear uptrend, prior uptrend, on top, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-07-22 | Breakout on 2026-09-24 over the pivot ₹98.35 on volume +187.9% vs normal; last close ₹88.67, -9.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, rs recovery, rs outperform |
| Cup with handle | 2026-02-25 | Breakout on 2026-05-14 over the pivot ₹113.13 on volume +462.7% vs normal; last close ₹88.67, -21.6% from the pivot — since fallen below the base's last low | no | clear uptrend, rounded, base length, upper half, above 10wk, rs in base, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
