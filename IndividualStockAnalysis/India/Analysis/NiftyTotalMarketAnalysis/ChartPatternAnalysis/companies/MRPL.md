# MRPL — Mangalore Refinery & Petrochemicals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 40 sessions; pivot ₹190.72 is 22.2% above the last close ₹156.09.** Does not qualify — fails clear uptrend, vs market, base length, rs in base, rs outperform.

![weekly chart with the general market](../charts/MRPL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +1.5%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-01-07 (21.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.24x the average day of the 10 weeks before them — lighter — week by week 0.31x → 0.23x → 0.20x (falling), while the price went -11.1%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (13,699,134 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 4,264,286 | 0.31x | -5.6% |
| 2026-12-04 | 5 | 3,140,834 | 0.23x | -2.6% |
| 2026-12-11 | 5 | 2,786,585 | 0.20x | -3.3% |
| **The 3 weeks** | 14 | 3,335,302 | **0.24x** | **-11.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹156.09 | ₹212.31 | ₹136.02 | 26.5% | ₹169.42 | ₹165.58 | 11,990,019 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹191.49 | 2026-10-15 | ₹191.49 |
| 1st bottom | 2026-10-26 | ₹159.00 |
| middle of the W | 2026-10-28 | ₹190.72 |
| 2nd bottom -2.1% | 2026-12-11 | ₹155.60 |
| Pivot | 2026-10-28 | ₹190.72 |
| Last close | 2026-12-11 | ₹156.09 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.8% under the year's high ₹212.31 (2026-03-06); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 40.8% from ₹136.02 (2026-01-12) to ₹191.49 (2026-10-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 6.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 25.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.7% from the peak ₹191.49 (2026-10-15) to the low ₹155.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.7% against the Nifty 500's 3.8% over the same weeks: 5.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.9 months, 2026-10-15 to 2026-12-11 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹155.60 (2026-12-11) is -2.1% against the first ₹159.00 (2026-10-26) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹190.72 (2026-10-28) is 0.4% below the peak ₹191.49 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹190.72 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.7% down from the top, 1.9 months from the start (2026-10-15) to the second bottom (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.0 weeks, 2026-10-15 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 86 (first third = 100); -16.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.4% over 12 weeks (2026-03-06 → 2026-05-29) and has improved for 28 weeks since; still 29.9% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +0.3%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -18.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-16 | Second base forming for 103 sessions; pivot ₹191.90 is 22.9% above the last close ₹156.09 (the same base also meets the base on top of base and flat base rules) | no | three bottoms, rs outperform |
| Base on top of base | 2026-10-14 | Second base forming for 41 sessions; pivot ₹191.49 is 22.7% above the last close ₹156.09 | no | on top, market new lows, rs in base, rs outperform |
| Double bottom | 2026-09-10 | Breakout on 2026-10-07 over the pivot ₹180.80 on volume +101.8% vs normal; last close ₹156.09, -13.7% from the pivot | no | vs market, base length, consolidation, rs outperform |
| Cup with handle | 2026-07-23 | Breakout on 2026-08-11 over the pivot ₹176.30 on volume +317.3% vs normal; last close ₹156.09, -11.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-04-24 | Breakout on 2026-07-16 over the pivot ₹171.25 on volume +2358.7% vs normal; last close ₹156.09, -8.9% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, handle drop, rs in base, rs recovery |
| Flat base | 2026-06-15 | Breakout on 2026-07-16 over the pivot ₹171.25 on volume +2358.7% vs normal; last close ₹156.09, -8.9% from the pivot | no | clear uptrend, flat length, flat depth, consolidation, rs recovery |
| Base on top of base | 2026-02-09 | Breakout on 2026-02-25 over the pivot ₹198.50 on volume +11.4% vs normal; last close ₹156.09, -21.4% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2025-11-17 | Breakout on 2026-02-09 over the pivot ₹190.67 on volume +78.6% vs normal; last close ₹156.09, -18.1% from the pivot | no | clear uptrend, on top |
| Double bottom | 2025-11-17 | Breakout on 2026-01-29 over the pivot ₹164.00 on volume +396.1% vs normal; last close ₹156.09, -4.8% from the pivot | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
