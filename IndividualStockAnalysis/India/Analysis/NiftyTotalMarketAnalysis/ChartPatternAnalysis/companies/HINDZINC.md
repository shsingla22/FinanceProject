# HINDZINC — Hindustan Zinc Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 215 sessions; pivot ₹678.25 is 23.7% above the last close ₹548.30.** Does not qualify — fails vs market, base length, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/HINDZINC.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +10.6%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-11-21 (20.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.08x the average day of the 10 weeks before them — about the same — week by week 1.54x → 0.89x → 0.66x (falling), while the price went +5.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,911,102 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 6,037,517 | 1.54x | +4.5% |
| 2026-12-04 | 5 | 3,464,875 | 0.89x | -1.3% |
| 2026-12-08 (in progress) | 2 | 2,573,251 | 0.66x | +1.9% |
| **The 3 weeks** | 11 | 4,238,268 | **1.08x** | **+5.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹548.30 | ₹733.00 | ₹482.00 | 25.2% | ₹536.12 | ₹559.90 | 3,958,009 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹733.00 | 2026-01-27 | ₹733.00 |
| 1st bottom | 2026-03-23 | ₹484.00 |
| middle of the W | 2026-05-14 | ₹678.25 |
| 2nd bottom +1.3% | 2026-10-26 | ₹490.50 |
| Pivot | 2026-05-14 | ₹678.25 |
| Last close | 2026-12-08 | ₹548.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 93.8% from ₹378.15 (2025-03-03) to ₹733.00 (2026-01-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 13.5%, 5.6%, 10.0%, 6.6%, 3.6%, 2.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 36.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-15, 2026-08-07, 2026-08-21, 2026-08-28); 1 such down week(s) (2026-11-20) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 34.0% from the peak ₹733.00 (2026-01-27) to the low ₹484.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 34.0% against the Nifty 500's 13.1% over the same weeks: 2.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 10.3 months, 2026-01-27 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹490.50 (2026-10-26) is +1.3% against the first ₹484.00 (2026-03-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹678.25 (2026-05-14) is 7.5% below the peak ₹733.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹678.25 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 34.0% down from the top, 8.9 months from the start (2026-01-27) to the second bottom (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 43.0 weeks, 2026-01-27 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-02-01, 2026-03-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 93 (first third = 100); -10.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 29.6% over 43 weeks (2026-01-23 → 2026-11-20) and has improved for 3 weeks since; still 26.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -1.4%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-14 | Right side of the W forming for 143 sessions; pivot ₹632.00 is 15.3% above the last close ₹548.30 | no | vs market, base length, second bottom, rs recovery, rs outperform |
| Flat base | 2026-11-11 | Flat base forming for 19 sessions; pivot ₹582.60 is 6.3% above the last close ₹548.30 | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |
| Base on top of base | 2025-12-26 | Breakout on 2026-01-20 over the pivot ₹670.95 on volume +371.8% vs normal; last close ₹548.30, -18.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | short advance, second length, market new lows, consolidation |
| Flat base | 2025-10-14 | Breakout on 2025-12-12 over the pivot ₹532.00 on volume +546.0% vs normal; last close ₹548.30, +3.1% from the pivot | no | rs outperform |
| Base on top of base | 2025-06-10 | Breakout on 2025-12-12 over the pivot ₹546.80 on volume +546.0% vs normal; last close ₹548.30, +0.3% from the pivot | no | clear uptrend, prior uptrend, on top, market new lows, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
