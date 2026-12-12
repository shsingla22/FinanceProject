# UJJIVANSFB — Ujjivan Small Finance Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 47 sessions; pivot ₹62.85 is 16.5% above the last close ₹53.93.** Does not qualify — fails vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/UJJIVANSFB.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -1.9%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-12-12 (7.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.13x the average day of the 10 weeks before them — about the same — week by week 1.27x → 1.08x → 1.02x (falling), while the price went -9.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (17,412,077 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 22,042,498 | 1.27x | -4.0% |
| 2026-12-04 | 5 | 18,724,779 | 1.08x | -5.4% |
| 2026-12-08 (in progress) | 2 | 17,755,426 | 1.02x | -0.7% |
| **The 3 weeks** | 11 | 19,754,976 | **1.13x** | **-9.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹53.93 | ₹73.94 | ₹49.24 | 27.1% | ₹58.23 | ₹61.70 | 19,035,484 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹68.30 | 2026-09-30 | ₹68.30 |
| 1st bottom | 2026-10-30 | ₹53.00 |
| middle of the W | 2026-11-25 | ₹62.85 |
| 2nd bottom +0.5% | 2026-12-04 | ₹53.25 |
| Pivot | 2026-11-25 | ₹62.85 |
| Last close | 2026-12-08 | ₹53.93 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.6% under the year's high ₹73.94 (2026-08-20); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 55.8% from ₹43.85 (2025-09-26) to ₹68.30 (2026-09-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 9.6%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 97.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 22.4% from the peak ₹68.30 (2026-09-30) to the low ₹53.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.4% against the Nifty 500's 3.8% over the same weeks: 5.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.3 months, 2026-09-30 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹53.25 (2026-12-04) is +0.5% against the first ₹53.00 (2026-10-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹62.85 (2026-11-25) is 8.0% below the peak ₹68.30 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹62.85 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.4% down from the top, 2.1 months from the start (2026-09-30) to the second bottom (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.4 weeks, 2026-09-30 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 88 then 81 (first third = 100); -26.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.1% over 20 weeks (2026-07-24 → 2026-12-08) and has improved for 0 weeks since; still 28.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +3.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-01-23 | Breakout on 2026-07-23 over the pivot ₹68.00 on volume +992.4% vs normal; last close ₹53.93, -20.7% from the pivot | no | short advance, on top |
| Base on top of base | 2025-11-26 | Breakout on 2026-01-05 over the pivot ₹56.30 on volume +301.9% vs normal; last close ₹53.93, -4.2% from the pivot (the same base also meets the ascending base and flat base rules) | no | market new lows |
| Cup with handle | 2025-12-01 | Breakout on 2026-01-02 over the pivot ₹55.10 on volume +59.0% vs normal; last close ₹53.93, -2.1% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2025-12-01 | Breakout on 2026-01-02 over the pivot ₹55.10 on volume +59.0% vs normal; last close ₹53.93, -2.1% from the pivot | no | depth, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
