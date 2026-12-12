# VOLTAMP — Voltamp Transformers Ltd

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 73 sessions; pivot ₹11,094.00 is 17.3% above the last close ₹9,461.50.** Does not qualify — fails vs market, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/VOLTAMP.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +18.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-09-20 (20.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.96x the average day of the 10 weeks before them — about the same — week by week 0.60x → 0.86x → 1.92x (rising), while the price went -2.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (21,824 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 13,006 | 0.60x | -0.6% |
| 2026-12-04 | 5 | 18,768 | 0.86x | -0.4% |
| 2026-12-08 (in progress) | 2 | 41,850 | 1.92x | -1.7% |
| **The 3 weeks** | 11 | 20,869 | **0.96x** | **-2.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹9,461.50 | ₹12,863.00 | ₹6,666.00 | 26.4% | ₹9,910.40 | ₹10,081.08 | 22,317 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹11,699.00 | 2026-08-24 | ₹11,699.00 |
| 1st bottom | 2026-08-25 | ₹10,670.00 |
| middle of the W | 2026-09-04 | ₹11,550.00 |
| 2nd bottom -3.9% | 2026-09-16 | ₹10,259.00 |
| Pivot | 2026-09-22 | ₹11,094.00 |
| Last close | 2026-12-08 | ₹9,461.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.0% under the year's high ₹12,863.00 (2026-05-04); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 75.5% from ₹6,666.00 (2026-01-27) to ₹11,699.00 (2026-08-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 7.3%, 3.0%, 5.3%, 2.9%, 3.2%, 2.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 36.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 12.3% from the peak ₹11,699.00 (2026-08-24) to the low ₹10,259.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.3% against the Nifty 500's 4.8% over the same weeks: 2.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.5 months, 2026-08-24 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹10,259.00 (2026-09-16) is -3.9% against the first ₹10,670.00 (2026-08-25) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹11,550.00 (2026-09-04) is 1.3% below the peak ₹11,699.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹11,094.00 (2026-09-22) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 53 sessions (10.6 weeks) from 2026-09-22 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹9,299.00 on 2026-10-29, 11.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 18.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹9,299.00 against the base's midpoint ₹10,979.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹9,299.00 against the 10-week average ₹10,640.25 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 16.2% from the pivot ₹11,094.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.3% down from the top, 0.8 months from the start (2026-08-24) to the second bottom (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 14.6 weeks, 2026-08-24 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-04, 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 84 (first third = 100); -17.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.7% over 32 weeks (2026-04-30 → 2026-12-08) and has improved for 0 weeks since; still 24.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -1.6%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -17.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-24 | Second base forming for 73 sessions; pivot ₹11,699.00 is 23.6% above the last close ₹9,461.50 | no | clear uptrend, on top, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-05-04 | Breakout on 2026-08-24 over the pivot ₹11,144.00 on volume +179.7% vs normal; last close ₹9,461.50, -15.1% from the pivot | no | vs market, second bottom, rs recovery |
| Flat base | 2026-06-23 | Breakout on 2026-08-24 over the pivot ₹11,144.00 on volume +179.7% vs normal; last close ₹9,461.50, -15.1% from the pivot | no | clear uptrend, flat depth, rs recovery |
| Double bottom | 2026-06-23 | Breakout on 2026-08-21 over the pivot ₹10,585.00 on volume +183.5% vs normal; last close ₹9,461.50, -10.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge, rs recovery |
| Base on top of base | 2026-02-27 | Breakout on 2026-04-16 over the pivot ₹9,746.00 on volume +186.9% vs normal; last close ₹9,461.50, -2.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |
| Cup with handle | 2026-02-27 | Breakout on 2026-04-01 over the pivot ₹8,802.00 on volume +23.2% vs normal; last close ₹9,461.50, +7.5% from the pivot | no | clear uptrend, depth, rounded, base length, upper half, breakout volume |
| Double bottom | 2026-02-27 | Breakout on 2026-04-01 over the pivot ₹8,802.00 on volume +23.2% vs normal; last close ₹9,461.50, +7.5% from the pivot | no | clear uptrend, depth, base length, breakout volume |
| Double bottom | 2025-07-10 | Breakout on 2026-02-18 over the pivot ₹8,374.00 on volume +151.5% vs normal; last close ₹9,461.50, +13.0% from the pivot | no | clear uptrend, vs market, base length, second bottom, upper half, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
