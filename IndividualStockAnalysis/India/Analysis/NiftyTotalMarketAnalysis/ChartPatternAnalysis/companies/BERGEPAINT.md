# BERGEPAINT — Berger Paints India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 83 sessions; pivot ₹510.00 is 16.1% above the last close ₹439.35.** Does not qualify — fails clear uptrend, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BERGEPAINT.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -20.8%, Nifty 500 +1.6%, Nifty Midcap 150 +2.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1999-11-24 (27.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.18x the average day of the 10 weeks before them — heavier — week by week 1.03x → 1.63x → 3.65x (rising), while the price went -5.4%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (395,426 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 407,194 | 1.03x | +0.5% |
| 2026-12-04 | 5 | 645,650 | 1.63x | +1.9% |
| 2026-12-11 | 5 | 1,444,852 | 3.65x | -7.6% |
| **The 3 weeks** | 14 | 862,949 | **2.18x** | **-5.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹439.35 | ₹569.15 | ₹391.10 | 22.8% | ₹468.02 | ₹490.42 | 476,818 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹565.90 | 2026-08-13 | ₹565.90 |
| 1st bottom | 2026-09-29 | ₹441.10 |
| middle of the W | 2026-11-05 | ₹510.00 |
| 2nd bottom -1.1% | 2026-12-11 | ₹436.40 |
| Pivot | 2026-11-05 | ₹510.00 |
| Last close | 2026-12-11 | ₹439.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.8% under the year's high ₹594.55 (2025-11-21); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 44.7% from ₹391.10 (2026-03-16) to ₹565.90 (2026-08-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 8.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 31.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-11) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 22.9% from the peak ₹565.90 (2026-08-13) to the low ₹436.40 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.9% against the Nifty 500's 9.4% over the same weeks: 2.4x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.9 months, 2026-08-13 to 2026-12-11 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹436.40 (2026-12-11) is -1.1% against the first ₹441.10 (2026-09-29) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹510.00 (2026-11-05) is 9.9% below the peak ₹565.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹510.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.9% down from the top, 3.9 months from the start (2026-08-13) to the second bottom (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.6 weeks, 2026-08-13 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-11); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 92 (first third = 100); -21.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.8% over 25 weeks (2026-06-19 → 2026-12-11) and has improved for 0 weeks since; still 23.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -14.5%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -14.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-05 | Right side of the W forming for 26 sessions; pivot ₹484.00 is 10.2% above the last close ₹439.35 | no | clear uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-05 | Flat base forming for 26 sessions; pivot ₹510.00 is 16.1% above the last close ₹439.35 | no | clear uptrend, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-08-12 | Second base forming for 84 sessions; pivot ₹565.90 is 28.8% above the last close ₹439.35 | no | clear uptrend, on top, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-06-19 | Breakout on 2026-08-12 over the pivot ₹559.70 on volume +223.2% vs normal; last close ₹439.35, -21.5% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | on top, market new lows |
| Double bottom | 2026-06-19 | Breakout on 2026-07-29 over the pivot ₹513.35 on volume +38.7% vs normal; last close ₹439.35, -14.4% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2025-12-22 | Breakout on 2026-06-19 over the pivot ₹540.35 on volume +1141.7% vs normal; last close ₹439.35, -18.7% from the pivot — since fallen below the base's last low | no | vs market, rounded, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-05-14 | Breakout on 2026-06-19 over the pivot ₹530.00 on volume +1141.7% vs normal; last close ₹439.35, -17.1% from the pivot | no | clear uptrend, depth, vs market, base length, rs recovery, rs outperform |
| Flat base | 2026-05-14 | Breakout on 2026-06-19 over the pivot ₹540.35 on volume +1141.7% vs normal; last close ₹439.35, -18.7% from the pivot — since fallen below the base's last low | no | clear uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
