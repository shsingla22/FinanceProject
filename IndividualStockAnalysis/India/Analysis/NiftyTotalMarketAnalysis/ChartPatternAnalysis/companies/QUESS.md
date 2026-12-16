# QUESS — Quess Corp Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 73 sessions; pivot ₹356.60 is 11.5% above the last close ₹319.85.** Does not qualify — fails upper half, above 10wk, handle drop, rs in base, rs recovery.

![weekly chart with the general market](../charts/QUESS.png)

**The market around it.** It ranks 826 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +53.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-07-12 (10.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.67x the average day of the 10 weeks before them — lighter — week by week 0.57x → 0.61x → 1.04x (rising), while the price went -2.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (315,709 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 179,528 | 0.57x | +3.3% |
| 2026-12-11 | 5 | 193,173 | 0.61x | +0.0% |
| 2026-12-15 (in progress) | 2 | 328,418 | 1.04x | -5.4% |
| **The 3 weeks** | 12 | 210,028 | **0.67x** | **-2.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹319.85 | ₹388.75 | ₹166.30 | 17.7% | ₹326.74 | ₹312.16 | 238,800 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹388.75 | 2026-08-31 | ₹388.75 |
| 1st bottom | 2026-09-08 | ₹324.00 |
| middle of the W | 2026-09-22 | ₹372.25 |
| 2nd bottom -2.4% | 2026-10-09 | ₹316.25 |
| Pivot | 2026-11-11 | ₹356.60 |
| Last close | 2026-12-15 | ₹319.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 133.8% from ₹166.30 (2026-03-30) to ₹388.75 (2026-08-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 12.1%, 8.1%, 7.3%, 5.9%, 4.7%, 13.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 40.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.6% from the peak ₹388.75 (2026-08-31) to the low ₹316.25 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.6% against the Nifty 500's 7.8% over the same weeks: 2.4x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.5 months, 2026-08-31 to 2026-12-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹316.25 (2026-10-09) is -2.4% against the first ₹324.00 (2026-09-08) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹372.25 (2026-09-22) is 4.2% below the peak ₹388.75 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹356.60 (2026-11-11) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹306.05 on 2026-12-15, 8.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 25.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹306.05 against the base's midpoint ₹352.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹306.05 against the 10-week average ₹326.74 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 14.2% from the pivot ₹356.60 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.6% down from the top, 1.3 months from the start (2026-08-31) to the second bottom (2026-10-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 14.6 weeks, 2026-08-31 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 91 (first third = 100); -13.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.5% over 16 weeks (2026-08-28 → 2026-12-15) and has improved for 0 weeks since; still 16.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +30.3%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-11 | Right side of the W forming for 24 sessions; pivot ₹348.85 is 9.1% above the last close ₹319.85 | no | vs market, base length, rs in base, rs recovery |
| Flat base | 2026-11-11 | Flat base forming for 24 sessions; pivot ₹356.60 is 11.5% above the last close ₹319.85 | no | flat length, rs in base, rs recovery |
| Cup with handle | 2026-08-31 | Breakout on 2026-09-21 over the pivot ₹359.85 on volume -4.5% vs normal; last close ₹319.85, -11.1% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, breakout volume, consolidation |
| Base on top of base | 2026-07-31 | Breakout on 2026-08-26 over the pivot ₹350.75 on volume +596.6% vs normal; last close ₹319.85, -8.8% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Base on top of base | 2026-07-07 | Breakout on 2026-07-31 over the pivot ₹319.95 on volume +1625.9% vs normal; last close ₹319.85, -0.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation |
| Flat base | 2026-05-05 | Breakout on 2026-06-30 over the pivot ₹254.70 on volume +204.1% vs normal; last close ₹319.85, +25.6% from the pivot | no | clear uptrend, flat depth, sideways, rs recovery |
| Double bottom | 2025-10-28 | Breakout on 2026-01-07 over the pivot ₹220.00 on volume +16.7% vs normal; last close ₹319.85, +45.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
