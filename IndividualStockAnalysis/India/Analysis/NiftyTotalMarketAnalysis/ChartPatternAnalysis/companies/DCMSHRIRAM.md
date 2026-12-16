# DCMSHRIRAM — DCM Shriram Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 280 sessions; pivot ₹1,325.00 is 52.6% above the last close ₹868.20.** Does not qualify — fails vs market, base length, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/DCMSHRIRAM.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -29.1%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-04-12 (31.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.32x the average day of the 10 weeks before them — lighter — week by week 0.38x → 0.19x → 0.50x (mixed), while the price went -1.3%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (119,093 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 45,277 | 0.38x | +0.2% |
| 2026-12-11 | 5 | 22,619 | 0.19x | -0.6% |
| 2026-12-15 (in progress) | 2 | 59,924 | 0.50x | -1.0% |
| **The 3 weeks** | 12 | 38,277 | **0.32x** | **-1.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹868.20 | ₹1,325.00 | ₹865.00 | 34.5% | ₹904.96 | ₹979.44 | 104,153 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,409.00 | 2025-10-29 | ₹1,409.00 |
| 1st bottom | 2026-03-09 | ₹945.10 |
| middle of the W | 2026-05-06 | ₹1,325.00 |
| 2nd bottom +2.5% | 2026-08-13 | ₹969.10 |
| Pivot | 2026-05-06 | ₹1,325.00 |
| Last close | 2026-12-15 | ₹868.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.2% under the year's high ₹1,502.30 (2025-07-24); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 56.1% from ₹902.60 (2025-03-04) to ₹1,409.00 (2025-10-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 5 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 3.1%, 3.2%, 2.6%, 5.2%, 4.8%, 4.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-27) traded 17.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 7 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-08-21, 2026-10-09, 2026-10-16); 2 such down week(s) (2026-04-24, 2026-05-15) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 32.9% from the peak ₹1,409.00 (2025-10-29) to the low ₹945.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 32.9% against the Nifty 500's 8.5% over the same weeks: 3.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 13.5 months, 2025-10-29 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹969.10 (2026-08-13) is +2.5% against the first ₹945.10 (2026-03-09) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,325.00 (2026-05-06) is 6.0% below the peak ₹1,409.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,325.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 32.9% down from the top, 9.5 months from the start (2025-10-29) to the second bottom (2026-08-13) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 56.0 weeks, 2025-10-29 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-04-24); 7 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-01-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 82 (first third = 100); -33.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 33.7% over 33 weeks (2026-04-30 → 2026-12-15) and has improved for 0 weeks since; still 33.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -17.2%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-05 | Second base forming for 50 sessions; pivot ₹1,153.90 is 32.9% above the last close ₹868.20 | no | clear uptrend, prior uptrend, on top, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-08-24 | Breakout on 2026-10-05 over the pivot ₹1,008.90 on volume +550.3% vs normal; last close ₹868.20, -13.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-06 over the pivot ₹1,266.70 on volume +197.4% vs normal; last close ₹868.20, -31.5% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-02-03 | Breakout on 2026-03-25 over the pivot ₹1,097.90 on volume +1.6% vs normal; last close ₹868.20, -20.9% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
