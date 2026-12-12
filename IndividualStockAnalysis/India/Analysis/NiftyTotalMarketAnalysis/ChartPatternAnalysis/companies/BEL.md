# BEL — Bharat Electronics Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 119 sessions; pivot ₹428.80 is 1.9% above the last close ₹421.00.** Does not qualify — fails prior uptrend, vs market, second bottom, upper half, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BEL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +3.5%, Nifty 500 +1.6%, Nifty 100 +0.4%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-07-19 (26.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.32x the average day of the 10 weeks before them — heavier — week by week 1.01x → 1.53x → 1.35x (mixed), while the price went +4.7%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (10,951,636 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 11,075,006 | 1.01x | +2.4% |
| 2026-12-04 | 5 | 16,726,028 | 1.53x | +2.2% |
| 2026-12-11 | 5 | 14,739,439 | 1.35x | +0.1% |
| **The 3 weeks** | 14 | 14,401,954 | **1.32x** | **+4.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹421.00 | ₹473.45 | ₹354.55 | 11.1% | ₹393.05 | ₹401.97 | 11,976,443 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹435.00 | 2026-06-23 | ₹435.00 |
| 1st bottom | 2026-06-29 | ₹403.55 |
| middle of the W | 2026-07-06 | ₹429.90 |
| 2nd bottom -5.3% | 2026-07-29 | ₹382.20 |
| Pivot | 2026-12-03 | ₹428.80 |
| Last close | 2026-12-11 | ₹421.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.1% under the year's high ₹473.45 (2026-03-06); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.4% from ₹361.20 (2025-08-28) to ₹435.00 (2026-06-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 8.6%, 3.7%, 2.9%, 4.5%, 4.3%, 5.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 58.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 1 such down week(s) (2026-07-31) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 12.1% from the peak ₹435.00 (2026-06-23) to the low ₹382.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.1% against the Nifty 500's 2.2% over the same weeks: 5.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 5.6 months, 2026-06-23 to 2026-12-11 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹382.20 (2026-07-29) is -5.3% against the first ₹403.55 (2026-06-29) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹429.90 (2026-07-06) is 1.2% below the peak ₹435.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹428.80 (2026-12-03) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-12-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹402.20 on 2026-12-08, 3.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 55.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹402.20 against the base's midpoint ₹408.60 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹402.20 against the 10-week average ₹391.87 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.2% from the pivot ₹428.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.1% down from the top, 1.2 months from the start (2026-06-23) to the second bottom (2026-07-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 23.8 weeks, 2026-06-23 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-31, 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 98 (first third = 100); -1.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.7% over 21 weeks (2026-03-06 → 2026-07-31) and has improved for 19 weeks since; still 16.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +4.6%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Breakout on 2026-11-27 over the pivot ₹410.00 on volume +51.8% vs normal; last close ₹421.00, +2.7% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-08-18 | Breakout on 2026-11-12 over the pivot ₹404.50 on volume +7.1% vs normal; last close ₹421.00, +4.1% from the pivot | no | clear uptrend, prior uptrend, rounded, shakeout, no wedge, breakout volume, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-08-18 | Breakout on 2026-11-04 over the pivot ₹383.85 on volume +126.9% vs normal; last close ₹421.00, +9.7% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-04-20 | Breakout on 2026-06-18 over the pivot ₹426.10 on volume +80.8% vs normal; last close ₹421.00, -1.2% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, rs in base |
| Base on top of base | 2026-01-28 | Breakout on 2026-03-06 over the pivot ₹467.90 on volume +37.0% vs normal; last close ₹421.00, -10.0% from the pivot (the same base also meets the flat base rules) | no | breakout volume |
| Saucer with handle | 2025-07-01 | Breakout on 2026-01-28 over the pivot ₹431.00 on volume +448.2% vs normal; last close ₹421.00, -2.3% from the pivot | no | vs market, handle length, upper half, above 10wk |
| Base on top of base | 2026-01-05 | Breakout on 2026-01-28 over the pivot ₹424.55 on volume +448.2% vs normal; last close ₹421.00, -0.8% from the pivot | no | second length, consolidation |
| Cup with handle | 2025-11-03 | Breakout on 2026-01-05 over the pivot ₹407.55 on volume +90.8% vs normal; last close ₹421.00, +3.3% from the pivot | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, rs in base, rs outperform |
| Double bottom | 2025-11-03 | Breakout on 2026-01-05 over the pivot ₹407.55 on volume +90.8% vs normal; last close ₹421.00, +3.3% from the pivot | no | depth, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge, rs in base, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
