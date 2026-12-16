# UJJIVANSFB — Ujjivan Small Finance Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 52 sessions; pivot ₹62.85 is 20.3% above the last close ₹52.25.** Does not qualify — fails vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/UJJIVANSFB.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -0.4%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-12-12 (7.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.13x the average day of the 10 weeks before them — about the same — week by week 1.00x → 1.19x → 1.27x (rising), while the price went -8.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (18,672,725 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 18,724,779 | 1.00x | -5.4% |
| 2026-12-11 | 5 | 22,291,445 | 1.19x | -3.5% |
| 2026-12-15 (in progress) | 2 | 23,688,802 | 1.27x | -0.3% |
| **The 3 weeks** | 12 | 21,038,227 | **1.13x** | **-8.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹52.25 | ₹73.94 | ₹49.24 | 29.3% | ₹57.16 | ₹61.64 | 19,842,104 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹68.30 | 2026-09-30 | ₹68.30 |
| 1st bottom | 2026-10-30 | ₹53.00 |
| middle of the W | 2026-11-25 | ₹62.85 |
| 2nd bottom -3.6% | 2026-12-11 | ₹51.10 |
| Pivot | 2026-11-25 | ₹62.85 |
| Last close | 2026-12-15 | ₹52.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.6% under the year's high ₹73.94 (2026-08-20); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 55.8% from ₹43.85 (2025-09-26) to ₹68.30 (2026-09-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 7.6%, 4.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 53.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.2% from the peak ₹68.30 (2026-09-30) to the low ₹51.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.2% against the Nifty 500's 3.8% over the same weeks: 6.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-09-30 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹51.10 (2026-12-11) is -3.6% against the first ₹53.00 (2026-10-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹62.85 (2026-11-25) is 8.0% below the peak ₹68.30 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹62.85 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 25.2% down from the top, 2.4 months from the start (2026-09-30) to the second bottom (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.4 weeks, 2026-09-30 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 88 then 79 (first third = 100); -28.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.0% over 21 weeks (2026-07-24 → 2026-12-15) and has improved for 0 weeks since; still 30.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -8.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -16.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-25 | Flat base forming for 15 sessions; pivot ₹62.85 is 20.3% above the last close ₹52.25 | no | clear uptrend, prior uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-01-23 | Breakout on 2026-07-23 over the pivot ₹68.00 on volume +992.4% vs normal; last close ₹52.25, -23.2% from the pivot | no | short advance, on top |
| Base on top of base | 2025-11-26 | Breakout on 2026-01-05 over the pivot ₹56.30 on volume +301.9% vs normal; last close ₹52.25, -7.2% from the pivot (the same base also meets the ascending base and flat base rules) | no | market new lows |
| Cup with handle | 2025-12-01 | Breakout on 2026-01-02 over the pivot ₹55.10 on volume +59.0% vs normal; last close ₹52.25, -5.2% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2025-12-01 | Breakout on 2026-01-02 over the pivot ₹55.10 on volume +59.0% vs normal; last close ₹52.25, -5.2% from the pivot | no | depth, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
