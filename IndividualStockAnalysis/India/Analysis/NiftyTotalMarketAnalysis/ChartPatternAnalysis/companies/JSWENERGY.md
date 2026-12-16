# JSWENERGY — JSW Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 26 sessions; pivot ₹509.10 is 2.7% above the last close ₹495.50.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JSWENERGY.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +9.8%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-01-04 (16.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.76x the average day of the 10 weeks before them — heavier — week by week 1.12x → 5.25x → 0.68x (mixed), while the price went +2.2%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,441,087 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,726,065 | 1.12x | +0.6% |
| 2026-12-11 | 5 | 12,803,615 | 5.25x | +1.2% |
| 2026-12-15 (in progress) | 2 | 1,666,943 | 0.68x | +0.4% |
| **The 3 weeks** | 12 | 6,748,524 | **2.76x** | **+2.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹495.50 | ₹617.35 | ₹427.75 | 19.7% | ₹494.57 | ₹527.66 | 3,560,167 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹529.95 | 2026-11-08 | ₹529.95 |
| 1st bottom | 2026-11-26 | ₹481.10 |
| middle of the W | 2026-12-01 | ₹509.10 |
| 2nd bottom -4.4% | 2026-12-11 | ₹460.00 |
| Pivot | 2026-12-01 | ₹509.10 |
| Last close | 2026-12-15 | ₹495.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.2% under the year's high ₹617.35 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.9% from ₹427.75 (2026-01-27) to ₹529.95 (2026-11-08) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 7.4%, 2.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 385.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-11); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.2% from the peak ₹529.95 (2026-11-08) to the low ₹460.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.2% against the Nifty 500's 1.4% over the same weeks: 9.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.2 months, 2026-11-08 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹460.00 (2026-12-11) is -4.4% against the first ₹481.10 (2026-11-26) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹509.10 (2026-12-01) is 3.9% below the peak ₹529.95 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹509.10 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.2% down from the top, 1.1 months from the start (2026-11-08) to the second bottom (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.2 weeks, 2026-11-08 to 2026-12-15 — a square box (4–7 weeks, 13.2% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 94 (first third = 100); -8.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.9% over 26 weeks (2026-05-29 → 2026-11-27) and has improved for 3 weeks since; still 22.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -12.5%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-05 | Second base forming for 28 sessions; pivot ₹529.95 is 7.0% above the last close ₹495.50 (the same base also meets the flat base rules) | no | on top, market new lows, rs recovery, rs outperform |
| Cup with handle | 2026-08-11 | Breakout on 2026-11-05 over the pivot ₹516.60 on volume -13.8% vs normal; last close ₹495.50, -4.1% from the pivot — since fallen below the base's last low | no | vs market, rounded, shakeout, upper half, above 10wk, breakout volume, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-05-29 | Breakout on 2026-08-10 over the pivot ₹572.85 on volume -25.4% vs normal; last close ₹495.50, -13.5% from the pivot — since fallen below the base's last low | no | vs market, base length, upper half, above 10wk, no wedge, breakout volume |
| Base on top of base | 2026-04-28 | Breakout on 2026-05-27 over the pivot ₹585.65 on volume +155.9% vs normal; last close ₹495.50, -15.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-16 over the pivot ₹534.80 on volume +72.7% vs normal; last close ₹495.50, -7.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, rs in base |
| Double bottom | 2026-03-13 | Breakout on 2026-04-15 over the pivot ₹523.25 on volume +99.8% vs normal; last close ₹495.50, -5.3% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, consolidation, rs in base, rs outperform |
| Cup with handle | 2026-01-05 | Breakout on 2026-03-12 over the pivot ₹506.25 on volume +634.3% vs normal; last close ₹495.50, -2.1% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Double bottom | 2025-10-07 | Breakout on 2026-03-12 over the pivot ₹506.25 on volume +634.3% vs normal; last close ₹495.50, -2.1% from the pivot | no | clear uptrend, vs market, shakeout, upper half, above 10wk, no wedge, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
