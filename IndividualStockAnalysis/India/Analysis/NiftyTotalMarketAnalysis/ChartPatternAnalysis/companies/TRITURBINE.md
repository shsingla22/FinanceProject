# TRITURBINE — Triveni Turbine Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 18 sessions; pivot ₹503.85 is 11.0% above the last close ₹453.95.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TRITURBINE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -13.4%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-10-28 (15.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.90x the average day of the 10 weeks before them — heavier — week by week 1.15x → 2.85x → 1.03x (mixed), while the price went -2.6%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (703,427 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 808,811 | 1.15x | -2.4% |
| 2026-12-04 | 5 | 2,004,000 | 2.85x | +5.4% |
| 2026-12-08 (in progress) | 2 | 723,200 | 1.03x | -5.3% |
| **The 3 weeks** | 11 | 1,336,513 | **1.90x** | **-2.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹453.95 | ₹787.60 | ₹428.35 | 42.4% | ₹478.61 | ₹573.67 | 857,048 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹519.70 | 2026-11-12 | ₹519.70 |
| 1st bottom | 2026-11-23 | ₹453.30 |
| middle of the W | 2026-12-03 | ₹503.85 |
| 2nd bottom -0.2% | 2026-12-08 | ₹452.60 |
| Pivot | 2026-12-03 | ₹503.85 |
| Last close | 2026-12-08 | ₹453.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 34.0% under the year's high ₹787.60 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.3% from ₹428.35 (2026-03-23) to ₹519.70 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 5.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 33.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 12.9% from the peak ₹519.70 (2026-11-12) to the low ₹452.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.9% against the Nifty 500's 1.4% over the same weeks: 9.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.9 months, 2026-11-12 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹452.60 (2026-12-08) is -0.2% against the first ₹453.30 (2026-11-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹503.85 (2026-12-03) is 3.0% below the peak ₹519.70 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹503.85 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.9% down from the top, 0.9 months from the start (2026-11-12) to the second bottom (2026-12-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-12 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 92 (first third = 100); -13.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 42.9% over 28 weeks (2026-05-29 → 2026-12-08) and has improved for 0 weeks since; still 42.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -31.6%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -12.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 18 sessions; pivot ₹519.70 is 14.5% above the last close ₹453.95 | no | clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |
| Ascending base | 2026-03-27 | Ascending base forming for 173 sessions; pivot ₹532.70 is 17.3% above the last close ₹453.95 | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-04-20 | Breakout on 2026-05-15 over the pivot ₹604.65 on volume +30.1% vs normal; last close ₹453.95, -24.9% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, rounded, base length, shakeout, upper half, breakout volume, consolidation, rs recovery |
| Saucer with handle | 2025-07-18 | Breakout on 2026-05-15 over the pivot ₹605.95 on volume +30.1% vs normal; last close ₹453.95, -25.1% from the pivot — since fallen below the base's last low | no | clear uptrend, saucer shallow, rounded, vs market, shakeout, upper half, breakout volume, rs recovery |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-15 over the pivot ₹605.95 on volume +30.1% vs normal; last close ₹453.95, -25.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, breakout volume, consolidation, rs recovery |
| Double bottom | 2025-11-11 | Breakout on 2026-04-20 over the pivot ₹554.95 on volume +7698.2% vs normal; last close ₹453.95, -18.2% from the pivot (another base of the same kind, from 2025-07-18, broke out the same day) | no | clear uptrend, prior uptrend, vs market, heavy selling, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
