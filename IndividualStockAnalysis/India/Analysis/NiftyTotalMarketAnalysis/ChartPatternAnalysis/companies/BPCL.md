# BPCL — Bharat Petroleum Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 88 sessions; pivot ₹322.90 is 7.8% above the last close ₹299.50.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, upper half, above 10wk, three bottoms, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BPCL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -16.5%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-09-13 (31.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.01x the average day of the 10 weeks before them — about the same — week by week 0.73x → 1.35x → 0.70x (mixed), while the price went -4.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,442,272 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 3,962,049 | 0.73x | -1.8% |
| 2026-12-04 | 5 | 7,357,061 | 1.35x | -5.2% |
| 2026-12-08 (in progress) | 2 | 3,812,652 | 0.70x | +2.4% |
| **The 3 weeks** | 11 | 5,478,073 | **1.01x** | **-4.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹299.50 | ₹391.65 | ₹266.60 | 23.5% | ₹298.23 | ₹305.57 | 5,486,548 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹329.95 | 2026-08-03 | ₹329.95 |
| 1st bottom | 2026-08-19 | ₹304.70 |
| middle of the W | 2026-08-26 | ₹326.35 |
| 2nd bottom -2.9% | 2026-09-11 | ₹296.00 |
| Pivot | 2026-11-11 | ₹322.90 |
| Last close | 2026-12-08 | ₹299.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.8% under the year's high ₹391.65 (2026-02-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.8% from ₹266.60 (2026-04-02) to ₹329.95 (2026-08-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.3%); ranges 11.0%, 6.9%, 4.5%, 3.5%, 8.4%, 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 73.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.3% from the peak ₹329.95 (2026-08-03) to the low ₹296.00 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.3% against the Nifty 500's 3.9% over the same weeks: 2.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.2 months, 2026-08-03 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹296.00 (2026-09-11) is -2.9% against the first ₹304.70 (2026-08-19) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹326.35 (2026-08-26) is 1.1% below the peak ₹329.95 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹322.90 (2026-11-11) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹288.05 on 2026-12-03, 4.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 73.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹288.05 against the base's midpoint ₹312.98 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹288.05 against the 10-week average ₹298.17 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.8% from the pivot ₹322.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.3% down from the top, 1.3 months from the start (2026-08-03) to the second bottom (2026-09-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.6 weeks, 2026-08-03 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 3 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11, 2026-10-01, 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 95 (first third = 100); -8.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.0% over 40 weeks (2026-02-27 → 2026-12-04) and has improved for 1 weeks since; still 25.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +5.0%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-11 | Right side of the W forming for 19 sessions; pivot ₹315.65 is 5.4% above the last close ₹299.50 | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-08-03 | Second base forming for 88 sessions; pivot ₹329.95 is 10.2% above the last close ₹299.50 (the same base also meets the ascending base and flat base rules) | no | clear uptrend, prior uptrend, on top, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-04-21 | Breakout on 2026-08-03 over the pivot ₹321.90 on volume -27.5% vs normal; last close ₹299.50, -7.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, shakeout, no wedge, breakout volume, rs outperform |
| Base on top of base | 2026-06-17 | Breakout on 2026-08-03 over the pivot ₹321.90 on volume -27.5% vs normal; last close ₹299.50, -7.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume, rs outperform |
| Double bottom | 2026-04-21 | Breakout on 2026-06-16 over the pivot ₹312.00 on volume -27.4% vs normal; last close ₹299.50, -4.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |
| Ascending base | 2025-07-08 | Breakout on 2026-02-09 over the pivot ₹388.15 on volume -24.2% vs normal; last close ₹299.50, -22.8% from the pivot — since fallen below the base's last low | no | three pullbacks, higher lows, market pullbacks, breakout volume |
| Base on top of base | 2025-11-04 | Breakout on 2025-12-31 over the pivot ₹381.55 on volume +64.6% vs normal; last close ₹299.50, -21.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
