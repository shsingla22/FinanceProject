# EMAMILTD — Emami Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 157 sessions; pivot ₹434.40 is 3.5% above the last close ₹419.60.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom, shakeout, upper half, heavy selling, rs recovery, rs outperform.

![weekly chart with the general market](../charts/EMAMILTD.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -19.6%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-08-03 (20.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.34x the average day of the 10 weeks before them — lighter — week by week 0.41x → 0.26x → 0.37x (mixed), while the price went -0.6%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,487,955 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 611,024 | 0.41x | -1.9% |
| 2026-12-04 | 5 | 390,535 | 0.26x | +0.7% |
| 2026-12-08 (in progress) | 2 | 552,071 | 0.37x | +0.5% |
| **The 3 weeks** | 11 | 500,083 | **0.34x** | **-0.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹419.60 | ₹550.90 | ₹357.00 | 23.8% | ₹395.14 | ₹395.15 | 927,665 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹477.00 | 2026-04-23 | ₹477.00 |
| 1st bottom | 2026-06-08 | ₹376.40 |
| middle of the W | 2026-07-03 | ₹435.00 |
| 2nd bottom -4.1% | 2026-09-01 | ₹361.15 |
| Pivot | 2026-11-25 | ₹434.40 |
| Last close | 2026-12-08 | ₹419.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.0% under the year's high ₹653.35 (2025-05-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.7% from ₹385.50 (2026-04-02) to ₹477.00 (2026-04-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 8.2%, 7.5%, 5.3%, 5.1%, 3.6%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-05) traded 43.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-18, 2026-09-25); 2 such down week(s) (2026-09-04, 2026-09-11) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 24.3% from the peak ₹477.00 (2026-04-23) to the low ₹361.15 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.3% against the Nifty 500's 4.7% over the same weeks: 5.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.5 months, 2026-04-23 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹361.15 (2026-09-01) is -4.1% against the first ₹376.40 (2026-06-08) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹435.00 (2026-07-03) is 8.8% below the peak ₹477.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹434.40 (2026-11-25) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹411.85 on 2026-12-07, 0.3% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 21.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹411.85 against the base's midpoint ₹419.07 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹411.85 against the 10-week average ₹395.18 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.2% from the pivot ₹434.40 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.3% down from the top, 4.3 months from the start (2026-04-23) to the second bottom (2026-09-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 31.4 weeks, 2026-04-23 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 4 down week(s) on 2x+ the 10-week average volume (2026-06-25, 2026-08-28, 2026-09-04, 2026-09-11); 1 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-06-05, 2026-08-07), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 93 (first third = 100); -15.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 29.1% over 32 weeks (2026-01-23 → 2026-09-04) and has improved for 14 weeks since; still 22.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +9.0%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-03 | Flat base forming for 109 sessions; pivot ₹435.00 is 3.7% above the last close ₹419.60 | no | clear uptrend, prior uptrend, flat depth, heavy selling, rs recovery, rs outperform |
| Base on top of base | 2026-11-25 | Second base forming for 10 sessions; pivot ₹434.40 is 3.5% above the last close ₹419.60 | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-07-03 | Breakout on 2026-11-19 over the pivot ₹419.60 on volume -41.8% vs normal; last close ₹419.60, +0.0% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, breakout volume, heavy selling, three bottoms, rs recovery, rs outperform |
| Double bottom | 2026-09-23 | Breakout on 2026-11-05 over the pivot ₹383.35 on volume +23.5% vs normal; last close ₹419.60, +9.5% from the pivot | no | clear uptrend, prior uptrend, base length, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
