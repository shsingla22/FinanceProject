# RELAXO — Relaxo Footwears Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 22 sessions; pivot ₹281.45 is 10.5% above the last close ₹254.75.** Does not qualify — fails clear uptrend, vs market, base length, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/RELAXO.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -37.0%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-06-17 (15.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.00x the average day of the 10 weeks before them — about the same — week by week 0.74x → 1.36x → 0.85x (mixed), while the price went -8.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (199,567 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 148,120 | 0.74x | -4.0% |
| 2026-12-04 | 5 | 271,830 | 1.36x | -0.6% |
| 2026-12-11 | 5 | 169,316 | 0.85x | -4.2% |
| **The 3 weeks** | 14 | 199,873 | **1.00x** | **-8.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹254.75 | ₹454.70 | ₹236.50 | 44.0% | ₹279.31 | ₹333.67 | 161,507 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹308.55 | 2026-11-11 | ₹308.55 |
| 1st bottom | 2026-11-19 | ₹263.55 |
| middle of the W | 2026-12-02 | ₹281.45 |
| 2nd bottom -3.7% | 2026-12-11 | ₹253.70 |
| Pivot | 2026-12-02 | ₹281.45 |
| Last close | 2026-12-11 | ₹254.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.1% under the year's high ₹454.70 (2026-07-20) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.5% from ₹236.50 (2026-03-30) to ₹308.55 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 7.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 58.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 17.8% from the peak ₹308.55 (2026-11-11) to the low ₹253.70 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.8% against the Nifty 500's 1.4% over the same weeks: 12.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.0 months, 2026-11-11 to 2026-12-11 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹253.70 (2026-12-11) is -3.7% against the first ₹263.55 (2026-11-19) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹281.45 (2026-12-02) is 8.8% below the peak ₹308.55 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹281.45 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.8% down from the top, 1.0 months from the start (2026-11-11) to the second bottom (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-11-11 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 88 (first third = 100); -15.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 44.2% over 21 weeks (2026-07-17 → 2026-12-11) and has improved for 0 weeks since; still 44.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -24.3%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -15.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-11 | Second base forming for 22 sessions; pivot ₹308.55 is 21.1% above the last close ₹254.75 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-10-14 | Breakout on 2026-11-11 over the pivot ₹298.25 on volume +89.0% vs normal; last close ₹254.75, -14.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-06-25 | Breakout on 2026-07-17 over the pivot ₹426.00 on volume +2407.7% vs normal; last close ₹254.75, -40.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-02-03 | Breakout on 2026-06-17 over the pivot ₹358.00 on volume -6.5% vs normal; last close ₹254.75, -28.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half, no wedge, breakout volume, rs recovery, rs outperform |
| Base on top of base | 2026-05-29 | Breakout on 2026-06-17 over the pivot ₹358.00 on volume -6.5% vs normal; last close ₹254.75, -28.8% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-04-16 | Breakout on 2026-05-29 over the pivot ₹318.00 on volume +7875.8% vs normal; last close ₹254.75, -19.9% from the pivot — since fallen below the base's last low | no | clear uptrend, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
