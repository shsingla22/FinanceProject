# ATGL — Adani Total Gas Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 109 sessions; pivot ₹674.80 is 27.8% above the last close ₹528.10.** Does not qualify — fails clear uptrend, vs market, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ATGL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -10.5%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-11-05 (8.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.52x the average day of the 10 weeks before them — lighter — week by week 0.56x → 0.50x → 0.46x (falling), while the price went -3.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (643,525 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 362,544 | 0.56x | -0.2% |
| 2026-12-11 | 5 | 319,425 | 0.50x | -1.6% |
| 2026-12-15 (in progress) | 2 | 296,502 | 0.46x | -1.9% |
| **The 3 weeks** | 12 | 333,571 | **0.52x** | **-3.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹528.10 | ₹859.85 | ₹462.80 | 38.6% | ₹552.34 | ₹630.37 | 472,926 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹750.00 | 2026-07-10 | ₹750.00 |
| 1st bottom | 2026-09-15 | ₹576.40 |
| middle of the W | 2026-09-18 | ₹674.80 |
| 2nd bottom -2.8% | 2026-10-08 | ₹560.00 |
| Pivot | 2026-09-18 | ₹674.80 |
| Last close | 2026-12-15 | ₹528.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.8% under the year's high ₹859.85 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.1% from ₹462.80 (2026-03-09) to ₹750.00 (2026-07-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 3.9%, 4.1%, 5.6%, 3.0%, 4.2%, 3.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 10.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.3% from the peak ₹750.00 (2026-07-10) to the low ₹560.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.3% against the Nifty 500's 9.2% over the same weeks: 2.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 5.2 months, 2026-07-10 to 2026-12-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹560.00 (2026-10-08) is -2.8% against the first ₹576.40 (2026-09-15) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹674.80 (2026-09-18) is 10.0% below the peak ₹750.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹674.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 25.3% down from the top, 3.0 months from the start (2026-07-10) to the second bottom (2026-10-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 21.8 weeks, 2026-07-10 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-04, 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 82 (first third = 100); -29.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 36.1% over 29 weeks (2026-05-29 → 2026-12-15) and has improved for 0 weeks since; still 36.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -26.7%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 24 sessions; pivot ₹594.50 is 12.6% above the last close ₹528.10 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-04-28 | Breakout on 2026-05-26 over the pivot ₹684.90 on volume +283.7% vs normal; last close ₹528.10, -22.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation |
| Cup with handle | 2026-03-12 | Breakout on 2026-04-28 over the pivot ₹649.50 on volume +166.7% vs normal; last close ₹528.10, -18.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, no wedge, consolidation, rs recovery |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-28 over the pivot ₹651.00 on volume +166.7% vs normal; last close ₹528.10, -18.9% from the pivot | no | clear uptrend, prior uptrend, short advance, consolidation, rs recovery |
| Double bottom | 2026-01-01 | Breakout on 2026-03-11 over the pivot ₹538.20 on volume +2570.8% vs normal; last close ₹528.10, -1.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Flat base | 2026-02-09 | Breakout on 2026-03-11 over the pivot ₹564.80 on volume +2570.8% vs normal; last close ₹528.10, -6.5% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
