# RGL — RENAISSANCE GLOBAL LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 52 sessions; pivot ₹154.60 is 7.7% above the last close ₹143.53.** Does not qualify — fails vs market, base length, shakeout, upper half, above 10wk, rs in base, rs recovery.

![weekly chart with the general market](../charts/RGL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,215). It ranks 1,215 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +19.0%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-12-12 (19.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.68x the average day of the 10 weeks before them — lighter — week by week 0.48x → 1.05x → 0.14x (mixed), while the price went +2.0%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (725,740 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 349,593 | 0.48x | +0.5% |
| 2026-12-04 | 5 | 759,422 | 1.05x | +3.4% |
| 2026-12-08 (in progress) | 2 | 101,572 | 0.14x | -1.9% |
| **The 3 weeks** | 11 | 490,784 | **0.68x** | **+2.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹143.53 | ₹173.80 | ₹85.00 | 17.4% | ₹147.89 | ₹133.88 | 572,525 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹173.80 | 2026-09-23 | ₹173.80 |
| 1st bottom | 2026-10-28 | ₹134.00 |
| middle of the W | 2026-11-11 | ₹162.00 |
| 2nd bottom +0.9% | 2026-11-26 | ₹135.15 |
| Pivot | 2026-12-01 | ₹154.60 |
| Last close | 2026-12-08 | ₹143.53 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 104.5% from ₹85.00 (2026-03-23) to ₹173.80 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.9%; the stock's usual weekly range 9.8%); ranges 7.0%, 10.7%, 4.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 42.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 22.9% from the peak ₹173.80 (2026-09-23) to the low ₹134.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.9% against the Nifty 500's 6.6% over the same weeks: 3.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-09-23 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹135.15 (2026-11-26) is +0.9% against the first ₹134.00 (2026-10-28) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹162.00 (2026-11-11) is 6.8% below the peak ₹173.80 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹154.60 (2026-12-01) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹142.10 on 2026-12-08, -0.7% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 24.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹142.10 against the base's midpoint ₹153.90 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹142.10 against the 10-week average ₹147.89 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.1% from the pivot ₹154.60 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.9% down from the top, 2.1 months from the start (2026-09-23) to the second bottom (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.4 weeks, 2026-09-23 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23, 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 88 then 81 (first third = 100); -20.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.4% over 7 weeks (2026-10-01 → 2026-11-20) and has improved for 3 weeks since; still 20.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +42.4%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 19 sessions; pivot ₹162.00 is 12.9% above the last close ₹143.53 | no | flat length, flat depth, consolidation, rs in base, rs recovery |
| Flat base | 2026-08-26 | Breakout on 2026-09-23 over the pivot ₹163.45 on volume +124.0% vs normal; last close ₹143.53, -12.2% from the pivot | no | flat length, flat depth, sideways, consolidation |
| Base on top of base | 2026-08-05 | Breakout on 2026-08-19 over the pivot ₹127.80 on volume +39.0% vs normal; last close ₹143.53, +12.3% from the pivot | no | clear uptrend, on top, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-07-02 | Breakout on 2026-08-05 over the pivot ₹124.77 on volume +29.7% vs normal; last close ₹143.53, +15.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume, rs recovery |
| Base on top of base | 2026-06-16 | Breakout on 2026-07-02 over the pivot ₹119.80 on volume -39.4% vs normal; last close ₹143.53, +19.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-05-08 | Breakout on 2026-06-16 over the pivot ₹108.99 on volume +937.9% vs normal; last close ₹143.53, +31.7% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs recovery, rs outperform |
| Flat base | 2026-04-15 | Breakout on 2026-05-07 over the pivot ₹110.58 on volume +46.2% vs normal; last close ₹143.53, +29.8% from the pivot | no | clear uptrend, flat length, consolidation, rs recovery, rs outperform |
| Double bottom | 2025-12-15 | Breakout on 2026-02-26 over the pivot ₹129.40 on volume +8219.7% vs normal; last close ₹143.53, +10.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
