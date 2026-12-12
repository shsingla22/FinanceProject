# INDUSTOWER — Indus Towers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 100 sessions; pivot ₹402.50 is 5.4% above the last close ₹382.00 (another base of the same kind, from 2026-05-29, forming too).** Does not qualify — fails clear uptrend, vs market, second bottom, upper half, above 10wk, rs recovery, rs outperform.

![weekly chart with the general market](../charts/INDUSTOWER.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -5.0%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2012-12-28 (13.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.68x the average day of the 10 weeks before them — lighter — week by week 0.55x → 0.91x → 0.36x (mixed), while the price went -1.3%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (4,595,317 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,530,019 | 0.55x | -2.4% |
| 2026-12-04 | 5 | 4,204,317 | 0.91x | -0.4% |
| 2026-12-08 (in progress) | 2 | 1,654,680 | 0.36x | +1.6% |
| **The 3 weeks** | 11 | 3,131,911 | **0.68x** | **-1.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹382.00 | ₹481.50 | ₹355.55 | 20.7% | ₹382.31 | ₹391.64 | 4,405,009 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹414.90 | 2026-07-16 | ₹414.90 |
| 1st bottom | 2026-07-27 | ₹382.50 |
| middle of the W | 2026-08-03 | ₹398.30 |
| 2nd bottom -5.0% | 2026-08-10 | ₹363.50 |
| Pivot | 2026-11-16 | ₹402.50 |
| Last close | 2026-12-08 | ₹382.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.8% under the year's high ₹481.50 (2026-02-19) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.7% from ₹312.55 (2025-09-03) to ₹414.90 (2026-07-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.4%); ranges 5.6%, 5.9%, 5.2%, 3.3%, 4.2%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 71.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 12.4% from the peak ₹414.90 (2026-07-16) to the low ₹363.50 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.4% against the Nifty 500's 1.9% over the same weeks: 6.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.8 months, 2026-07-16 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹363.50 (2026-08-10) is -5.0% against the first ₹382.50 (2026-07-27) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹398.30 (2026-08-03) is 4.0% below the peak ₹414.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹402.50 (2026-11-16) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹370.65 on 2026-12-04, 4.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 46.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹370.65 against the base's midpoint ₹389.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹370.65 against the 10-week average ₹381.74 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.9% from the pivot ₹402.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.4% down from the top, 0.8 months from the start (2026-07-16) to the second bottom (2026-08-10) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.0 weeks, 2026-07-16 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-31), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 98 (first third = 100); -9.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.3% over 37 weeks (2026-03-20 → 2026-12-04) and has improved for 1 weeks since; still 22.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -10.4%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-16 | Flat base forming for 100 sessions; pivot ₹414.90 is 8.6% above the last close ₹382.00 | no | clear uptrend, rs recovery, rs outperform |
| Cup with handle | 2026-01-09 | Breakout on 2026-02-09 over the pivot ₹452.00 on volume -9.0% vs normal; last close ₹382.00, -15.5% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Flat base | 2026-01-09 | Breakout on 2026-02-09 over the pivot ₹454.95 on volume -9.0% vs normal; last close ₹382.00, -16.0% from the pivot — since fallen below the base's last low | no | flat length, breakout volume |
| Base on top of base | 2025-12-05 | Breakout on 2025-12-24 over the pivot ₹421.95 on volume +15.5% vs normal; last close ₹382.00, -9.5% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
