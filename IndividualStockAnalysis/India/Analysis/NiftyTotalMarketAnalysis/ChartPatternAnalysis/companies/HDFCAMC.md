# HDFCAMC — HDFC Asset Management Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 203 sessions; pivot ₹2,872.40 is 5.8% above the last close ₹2,716.00.** Does not qualify — fails base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/HDFCAMC.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +6.1%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-08-06 (8.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.86x the average day of the 10 weeks before them — about the same — week by week 1.01x → 0.61x → 1.13x (mixed), while the price went +0.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (863,477 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 869,713 | 1.01x | -3.5% |
| 2026-12-11 | 5 | 526,560 | 0.61x | +2.7% |
| 2026-12-15 (in progress) | 2 | 972,146 | 1.13x | +1.2% |
| **The 3 weeks** | 12 | 743,805 | **0.86x** | **+0.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,716.00 | ₹2,901.50 | ₹2,205.60 | 6.4% | ₹2,567.66 | ₹2,548.34 | 854,006 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹2,901.50 | 2026-02-18 | ₹2,901.50 |
| 1st bottom | 2026-03-30 | ₹2,205.60 |
| middle of the W | 2026-05-08 | ₹2,872.40 |
| 2nd bottom +0.8% | 2026-09-29 | ₹2,223.30 |
| Pivot | 2026-05-08 | ₹2,872.40 |
| Last close | 2026-12-15 | ₹2,716.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 2.2% under the year's high ₹2,967.25 (2025-10-16); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.9% from ₹1,781.53 (2025-02-12) to ₹2,901.50 (2026-02-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.3%); ranges 6.1%, 5.5%, 3.5%, 6.0%, 4.7%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 103.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-07-17) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 24.0% from the peak ₹2,901.50 (2026-02-18) to the low ₹2,205.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.0% against the Nifty 500's 13.2% over the same weeks: 1.8x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 9.9 months, 2026-02-18 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹2,223.30 (2026-09-29) is +0.8% against the first ₹2,205.60 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹2,872.40 (2026-05-08) is 1.0% below the peak ₹2,901.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹2,872.40 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.0% down from the top, 7.3 months from the start (2026-02-18) to the second bottom (2026-09-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 40.6 weeks, 2026-02-18 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 93 (first third = 100); -3.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.2% over 22 weeks (2026-05-08 → 2026-10-09) and has improved for 10 weeks since; still 9.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +3.5%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-08 | Right side of the W forming for 152 sessions; pivot ₹2,838.40 is 4.5% above the last close ₹2,716.00 | no | clear uptrend, vs market, base length, rs recovery, rs outperform |
| Base on top of base | 2026-11-12 | Second base forming for 23 sessions; pivot ₹2,785.40 is 2.6% above the last close ₹2,716.00 (the same base also meets the flat base rules) | no | prior uptrend, market new lows, rs recovery, rs outperform |
| Double bottom | 2026-07-06 | Breakout on 2026-11-11 over the pivot ₹2,698.00 on volume +49.9% vs normal; last close ₹2,716.00, +0.7% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, three bottoms, rs recovery, rs outperform |
| Double bottom | 2026-08-25 | Breakout on 2026-11-04 over the pivot ₹2,458.70 on volume +91.3% vs normal; last close ₹2,716.00, +10.5% from the pivot | no | prior uptrend, base length, rs recovery, rs outperform |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-01 over the pivot ₹2,735.00 on volume +14.6% vs normal; last close ₹2,716.00, -0.7% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2025-10-16 | Breakout on 2026-02-10 over the pivot ₹2,786.00 on volume -7.1% vs normal; last close ₹2,716.00, -2.5% from the pivot | no | vs market, second bottom, breakout volume, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-12-19 | Breakout on 2026-02-04 over the pivot ₹2,696.00 on volume +218.1% vs normal; last close ₹2,716.00, +0.7% from the pivot | no | base length, second bottom, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
