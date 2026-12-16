# LICHSGFIN — LIC Housing Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 17 sessions; pivot ₹621.00 is 9.7% above the last close ₹565.85.** Does not qualify — fails depth, vs market, base length, second bottom, consolidation, rs in base, rs outperform.

![weekly chart with the general market](../charts/LICHSGFIN.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +6.1%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-07-29 (28.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.01x the average day of the 10 weeks before them — about the same — week by week 1.44x → 0.74x → 0.59x (falling), while the price went -4.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,437,176 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 4,949,445 | 1.44x | +1.6% |
| 2026-12-11 | 5 | 2,553,685 | 0.74x | -5.0% |
| 2026-12-15 (in progress) | 2 | 2,012,026 | 0.59x | -1.4% |
| **The 3 weeks** | 12 | 3,461,642 | **1.01x** | **-4.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹565.85 | ₹625.80 | ₹458.90 | 9.6% | ₹558.12 | ₹545.80 | 3,453,364 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹625.80 | 2026-11-20 | ₹625.80 |
| 1st bottom | 2026-11-27 | ₹590.50 |
| middle of the W | 2026-12-01 | ₹621.00 |
| 2nd bottom -4.7% | 2026-12-15 | ₹562.50 |
| Pivot | 2026-12-01 | ₹621.00 |
| Last close | 2026-12-15 | ₹565.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.4% from ₹458.90 (2026-03-23) to ₹625.80 (2026-11-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 26.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.1% from the peak ₹625.80 (2026-11-20) to the low ₹562.50 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.1% against the Nifty 500's 1.4% over the same weeks: 7.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-11-20 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹562.50 (2026-12-15) is -4.7% against the first ₹590.50 (2026-11-27) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹621.00 (2026-12-01) is 0.8% below the peak ₹625.80 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹621.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.1% down from the top, 0.8 months from the start (2026-11-20) to the second bottom (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-20 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 93 (first third = 100); -8.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 8.4% under its 52-week high (2026-11-20) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +2.2%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-17 | Second base forming for 20 sessions; pivot ₹625.80 is 10.6% above the last close ₹565.85 (the same base also meets the ascending base and flat base rules) | no | prior uptrend, market new lows, rs in base, rs outperform |
| Flat base | 2026-05-11 | Breakout on 2026-11-16 over the pivot ₹598.20 on volume +91.5% vs normal; last close ₹565.85, -5.4% from the pivot | no | clear uptrend, flat depth, three bottoms, rs outperform |
| Base on top of base | 2026-09-04 | Breakout on 2026-11-13 over the pivot ₹581.50 on volume -1.5% vs normal; last close ₹565.85, -2.7% from the pivot | no | clear uptrend, prior uptrend, on top, breakout volume, rs outperform |
| Double bottom | 2026-09-04 | Breakout on 2026-11-12 over the pivot ₹568.00 on volume -33.8% vs normal; last close ₹565.85, -0.4% from the pivot | no | prior uptrend, base length, breakout volume, rs in base, rs outperform |
| Cup with handle | 2026-06-15 | Breakout on 2026-09-03 over the pivot ₹543.40 on volume +185.6% vs normal; last close ₹565.85, +4.1% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, rs in base, rs recovery |
| Base on top of base | 2026-04-21 | Breakout on 2026-05-06 over the pivot ₹568.55 on volume +136.5% vs normal; last close ₹565.85, -0.5% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-01-02 | Breakout on 2026-04-21 over the pivot ₹551.40 on volume +218.7% vs normal; last close ₹565.85, +2.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, rs recovery, rs outperform |
| Double bottom | 2026-01-05 | Breakout on 2026-02-25 over the pivot ₹541.00 on volume +39.4% vs normal; last close ₹565.85, +4.6% from the pivot | no | clear uptrend, prior uptrend, depth, base length, second bottom, breakout volume, rs recovery, rs outperform |
| Double bottom | 2025-09-19 | Breakout on 2025-12-24 over the pivot ₹538.90 on volume -53.3% vs normal; last close ₹565.85, +5.0% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, upper half, above 10wk, breakout volume, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
