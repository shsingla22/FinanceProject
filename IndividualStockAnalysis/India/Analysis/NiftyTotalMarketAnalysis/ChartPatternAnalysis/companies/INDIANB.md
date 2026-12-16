# INDIANB — Indian Bank

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 17 sessions; pivot ₹964.45 is 5.0% above the last close ₹918.55.** Does not qualify — fails vs market.

![weekly chart with the general market](../charts/INDIANB.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +15.7%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-03-01 (19.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.98x the average day of the 10 weeks before them — about the same — week by week 1.19x → 0.78x → 0.95x (mixed), while the price went -1.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,589,664 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,898,857 | 1.19x | -1.8% |
| 2026-12-11 | 5 | 1,246,762 | 0.78x | +1.6% |
| 2026-12-15 (in progress) | 2 | 1,507,423 | 0.95x | -1.1% |
| **The 3 weeks** | 12 | 1,561,912 | **0.98x** | **-1.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹918.55 | ₹1,000.90 | ₹764.05 | 8.2% | ₹902.45 | ₹866.14 | 1,716,626 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,000.90 | 2026-04-15 | ₹1,000.90 |
| saucer low −23% ₹769.25 | 2026-07-08 | ₹769.25 |
| Pivot | 2026-11-20 | ₹964.45 |
| Last close | 2026-12-15 | ₹918.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 93.3% from ₹517.85 (2025-04-07) to ₹1,000.90 (2026-04-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 6.6%, 4.1%, 4.3%, 6.8%, 4.4%, 3.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 32.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-10, 2026-10-16, 2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 8.0 months, 2026-04-15 to 2026-12-15 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 23.1% from the left peak ₹1,000.90 (2026-04-15) to the low ₹769.25 (2026-07-08) | ✅ pass |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 10 of the saucer's 17 weekly closes (58.8%) in its lower third (≤ ₹846.47) | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.1% against the Nifty 500's 4.7% over the same weeks: 4.9x | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-20 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹899.00 on 2026-12-04, 2.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 84.7% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹899.00 against the base's midpoint ₹885.08 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹899.00 against the 10-week average ₹880.06 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.8% from the pivot ₹964.45 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹964.45 is 3.6% below the left peak ₹1,000.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.1% down from the top, 2.8 months from the start (2026-04-15) to the low (2026-07-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 33.6 weeks, 2026-04-15 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-04-30); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-04-30, 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 103 (first third = 100); -7.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.8% over 12 weeks (2026-04-10 → 2026-07-03) and has improved for 24 weeks since; still 12.4% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +8.1%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-11 | Second base forming for 24 sessions; pivot ₹964.45 is 5.0% above the last close ₹918.55 (the same base also meets the flat base rules) | no | market new lows, rs in base |
| Base on top of base | 2026-08-07 | Breakout on 2026-11-09 over the pivot ₹907.00 on volume +150.9% vs normal; last close ₹918.55, +1.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top |
| Cup with handle | 2026-09-03 | Breakout on 2026-11-05 over the pivot ₹876.50 on volume +236.9% vs normal; last close ₹918.55, +4.8% from the pivot | no | rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-04-15 | Breakout on 2026-11-05 over the pivot ₹876.50 on volume +236.9% vs normal; last close ₹918.55, +4.8% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, no wedge |
| Cup with handle | 2026-06-18 | Breakout on 2026-08-06 over the pivot ₹874.90 on volume -23.9% vs normal; last close ₹918.55, +5.0% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Flat base | 2026-07-10 | Breakout on 2026-08-06 over the pivot ₹874.90 on volume -23.9% vs normal; last close ₹918.55, +5.0% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-02-27 | Breakout on 2026-04-08 over the pivot ₹919.60 on volume +22.4% vs normal; last close ₹918.55, -0.1% from the pivot | no | base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation |
| Double bottom | 2026-02-27 | Breakout on 2026-04-08 over the pivot ₹919.60 on volume +22.4% vs normal; last close ₹918.55, -0.1% from the pivot | no | base length, second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation |
| Base on top of base | 2026-01-29 | Breakout on 2026-02-18 over the pivot ₹923.00 on volume +12.0% vs normal; last close ₹918.55, -0.5% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Cup with handle | 2025-11-18 | Breakout on 2026-01-22 over the pivot ₹872.80 on volume +182.4% vs normal; last close ₹918.55, +5.2% from the pivot | no | vs market, base length, upper half, above 10wk, no wedge |
| Ascending base | 2025-03-07 | Breakout on 2026-01-22 over the pivot ₹894.85 on volume +182.4% vs normal; last close ₹918.55, +2.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
