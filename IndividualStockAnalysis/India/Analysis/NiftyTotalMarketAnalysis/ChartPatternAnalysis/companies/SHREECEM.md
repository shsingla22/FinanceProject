# SHREECEM — Shree Cement Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 233 sessions; pivot ₹26,200.00 is 10.4% above the last close ₹23,735.00.** Does not qualify — fails clear uptrend, prior uptrend, base length, upper half, above 10wk, heavy selling, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SHREECEM.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -9.1%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-04-26 (31.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.49x the average day of the 10 weeks before them — lighter — week by week 0.51x → 0.40x → 0.67x (mixed), while the price went -5.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (37,485 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 19,125 | 0.51x | -4.2% |
| 2026-12-11 | 5 | 15,172 | 0.40x | +0.1% |
| 2026-12-15 (in progress) | 2 | 25,131 | 0.67x | -1.6% |
| **The 3 weeks** | 12 | 18,479 | **0.49x** | **-5.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹23,735.00 | ₹28,090.00 | ₹21,355.00 | 15.5% | ₹24,044.50 | ₹24,403.00 | 26,782 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹28,090.00 | 2026-01-06 | ₹28,090.00 |
| 1st bottom | 2026-03-23 | ₹22,550.00 |
| middle of the W | 2026-08-05 | ₹27,550.00 |
| 2nd bottom -3.9% | 2026-09-16 | ₹21,665.00 |
| Pivot | 2026-12-01 | ₹26,200.00 |
| Last close | 2026-12-15 | ₹23,735.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.5% under the year's high ₹32,490.00 (2025-07-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.2% from ₹24,817.80 (2025-01-13) to ₹28,090.00 (2026-01-06) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.5%; the stock's usual weekly range 4.1%); ranges 4.1%, 3.9%, 2.9%, 9.3%, 2.9%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 47.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-01) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 22.9% from the peak ₹28,090.00 (2026-01-06) to the low ₹21,665.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.9% against the Nifty 500's 14.5% over the same weeks: 1.6x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.3 months, 2026-01-06 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹21,665.00 (2026-09-16) is -3.9% against the first ₹22,550.00 (2026-03-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹27,550.00 (2026-08-05) is 1.9% below the peak ₹28,090.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹26,200.00 (2026-12-01) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹23,235.00 on 2026-12-15, 4.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 38.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹23,235.00 against the base's midpoint ₹24,877.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹23,235.00 against the 10-week average ₹24,044.50 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.3% from the pivot ₹26,200.00 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.9% down from the top, 8.3 months from the start (2026-01-06) to the second bottom (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 46.6 weeks, 2026-01-06 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-08-28, 2026-10-01); 0 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13, 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 91 (first third = 100); -14.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.5% over 47 weeks (2026-01-23 → 2026-12-15) and has improved for 0 weeks since; still 17.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -4.4%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-30 | Second base forming for 12 sessions; pivot ₹26,200.00 is 10.4% above the last close ₹23,735.00 | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-08-05 | Breakout on 2026-11-20 over the pivot ₹25,450.00 on volume +152.3% vs normal; last close ₹23,735.00, -6.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, shakeout, no wedge, heavy selling, rs recovery, rs outperform |
| Cup with handle | 2026-05-07 | Breakout on 2026-07-03 over the pivot ₹26,335.00 on volume -24.2% vs normal; last close ₹23,735.00, -9.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, rounded, base length, shakeout, no wedge, breakout volume, rs recovery |
| Cup with handle | 2026-01-06 | Breakout on 2026-06-24 over the pivot ₹25,990.00 on volume +113.2% vs normal; last close ₹23,735.00, -8.7% from the pivot | no | clear uptrend, prior uptrend, rounded, handle length, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-05-07 | Breakout on 2026-06-24 over the pivot ₹25,600.00 on volume +113.2% vs normal; last close ₹23,735.00, -7.3% from the pivot | no | clear uptrend, prior uptrend, depth, base length, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
