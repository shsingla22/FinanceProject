# GRASIM — Grasim Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 21 sessions; pivot ₹3,250.00 is 4.2% above the last close ₹3,119.10.** Does not qualify — fails rounded, upper half, above 10wk, rs in base, rs outperform.

![weekly chart with the general market](../charts/GRASIM.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +14.0%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-05-10 (31.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.14x the average day of the 10 weeks before them — about the same — week by week 0.81x → 1.28x → 1.46x (rising), while the price went +0.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (642,507 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 518,592 | 0.81x | +0.7% |
| 2026-12-04 | 5 | 822,133 | 1.28x | -3.1% |
| 2026-12-08 (in progress) | 2 | 938,792 | 1.46x | +3.1% |
| **The 3 weeks** | 11 | 732,965 | **1.14x** | **+0.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,119.10 | ₹3,411.10 | ₹2,502.50 | 8.6% | ₹3,029.96 | ₹3,129.23 | 656,423 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹3,411.10 | 2026-08-10 | ₹3,411.10 |
| cup low −17% ₹2,828.20 | 2026-10-22 | ₹2,828.20 |
| Pivot | 2026-11-08 | ₹3,250.00 |
| Last close | 2026-12-08 | ₹3,119.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.3% from ₹2,502.50 (2026-03-23) to ₹3,411.10 (2026-08-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.5%; the stock's usual weekly range 4.1%); ranges 8.4%, 7.6%, 3.6%, 5.1%, 7.5%, 4.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 30.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.1% from the left peak ₹3,411.10 (2026-08-10) to the low ₹2,828.20 (2026-10-22) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.1% against the Nifty 500's 9.0% over the same weeks: 1.9x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 13 weekly closes (38.5%) in its lower third (≤ ₹3,022.50) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.9 months, 2026-08-10 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹3,006.20 on 2026-12-07, 4.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 96.3% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹3,006.20 against the base's midpoint ₹3,119.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹3,006.20 against the 10-week average ₹3,025.55 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.5% from the pivot ₹3,250.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,250.00 is 4.7% below the left peak ₹3,411.10 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.1% down from the top, 2.4 months from the start (2026-08-10) to the low (2026-10-22) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.6 weeks, 2026-08-10 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 92 (first third = 100); -6.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 10.5% under its 52-week high (2026-09-11) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +2.3%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-10 | Second base forming for 83 sessions; pivot ₹3,411.10 is 9.4% above the last close ₹3,119.10 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, rs in base, rs outperform |
| Base on top of base | 2026-05-21 | Breakout on 2026-08-03 over the pivot ₹3,246.00 on volume -44.7% vs normal; last close ₹3,119.10, -3.9% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume, rs in base |
| Cup with handle | 2026-02-11 | Breakout on 2026-05-21 over the pivot ₹3,007.30 on volume +304.7% vs normal; last close ₹3,119.10, +3.7% from the pivot | no | prior uptrend, shakeout |
| Base on top of base | 2025-10-27 | Breakout on 2026-05-11 over the pivot ₹2,980.40 on volume -43.4% vs normal; last close ₹3,119.10, +4.7% from the pivot (the same base also meets the base on top of base and flat base rules) | no | prior uptrend, on top, breakout volume |
| Base on top of base | 2026-04-08 | Breakout on 2026-05-04 over the pivot ₹2,848.20 on volume -1.3% vs normal; last close ₹3,119.10, +9.5% from the pivot | no | prior uptrend, second length, market new lows, breakout volume, consolidation |
| Double bottom | 2026-02-11 | Breakout on 2026-04-08 over the pivot ₹2,668.40 on volume -16.0% vs normal; last close ₹3,119.10, +16.9% from the pivot | no | prior uptrend, base length, second bottom, upper half, above 10wk, breakout volume |
| Cup with handle | 2025-10-29 | Breakout on 2026-02-09 over the pivot ₹2,893.00 on volume +16.9% vs normal; last close ₹3,119.10, +7.8% from the pivot | no | depth, vs market, upper half, above 10wk, no wedge, breakout volume, rs outperform |
| Double bottom | 2025-10-29 | Breakout on 2026-02-09 over the pivot ₹2,891.20 on volume +16.9% vs normal; last close ₹3,119.10, +7.9% from the pivot | no | depth, vs market, second bottom, upper half, above 10wk, no wedge, breakout volume, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
