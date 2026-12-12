# DCBBANK — DCB Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹225.00 is 3.1% above the last close ₹218.32.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, consolidation.

![weekly chart with the general market](../charts/DCBBANK.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +26.1%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-10-27 (20.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.32x the average day of the 10 weeks before them — heavier — week by week 1.15x → 1.51x → 1.26x (mixed), while the price went -6.5%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,436,274 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,647,588 | 1.15x | -4.2% |
| 2026-12-04 | 5 | 2,172,025 | 1.51x | -5.8% |
| 2026-12-11 | 5 | 1,805,803 | 1.26x | +3.6% |
| **The 3 weeks** | 14 | 1,891,392 | **1.32x** | **-6.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹218.32 | ₹242.99 | ₹157.95 | 10.2% | ₹213.36 | ₹200.90 | 1,622,170 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹242.99 | 2026-11-25 | ₹242.99 |
| cup low −17% ₹202.50 | 2026-12-04 | ₹202.50 |
| Pivot | 2026-12-07 | ₹225.00 |
| Last close | 2026-12-11 | ₹218.32 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 53.8% from ₹157.95 (2026-03-30) to ₹242.99 (2026-11-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 6.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 102.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.7% from the left peak ₹242.99 (2026-11-25) to the low ₹202.50 (2026-12-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.7% against the Nifty 500's 1.4% over the same weeks: 11.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹216.00) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.5 months, 2026-11-25 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-07 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹209.88 on 2026-12-11, 1.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 88.4% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹209.88 against the base's midpoint ₹222.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹209.88 against the 10-week average ₹213.36 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.7% from the pivot ₹225.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹225.00 is 7.4% below the left peak ₹242.99 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.7% down from the top, 0.3 months from the start (2026-11-25) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.6 weeks, 2026-11-25 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 96 (first third = 100); -3.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 9.0% under its 52-week high (2026-09-11) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +25.2%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-25 | Second base forming for 13 sessions; pivot ₹242.99 is 11.3% above the last close ₹218.32 | no | second length, market new lows, consolidation |
| Base on top of base | 2026-09-08 | Breakout on 2026-11-23 over the pivot ₹237.22 on volume +28.9% vs normal; last close ₹218.32, -8.0% from the pivot | no | breakout volume |
| Double bottom | 2026-09-08 | Breakout on 2026-11-11 over the pivot ₹218.48 on volume +99.0% vs normal; last close ₹218.32, -0.1% from the pivot | no | vs market, base length, second bottom, rs in base |
| Flat base | 2026-04-27 | Breakout on 2026-08-25 over the pivot ₹206.00 on volume +433.3% vs normal; last close ₹218.32, +6.0% from the pivot | no | flat depth |
| Double bottom | 2026-07-27 | Breakout on 2026-08-21 over the pivot ₹196.76 on volume +726.9% vs normal; last close ₹218.32, +11.0% from the pivot | no | vs market, base length, consolidation, rs outperform |
| Cup with handle | 2026-01-29 | Breakout on 2026-02-10 over the pivot ₹198.00 on volume +56.4% vs normal; last close ₹218.32, +10.3% from the pivot | no | vs market, rounded, base length, shakeout, upper half, consolidation |
| Flat base | 2025-12-02 | Breakout on 2026-01-19 over the pivot ₹190.50 on volume -9.0% vs normal; last close ₹218.32, +14.6% from the pivot | no | breakout volume |
| Cup with handle | 2025-12-02 | Breakout on 2026-01-14 over the pivot ₹186.28 on volume +52.9% vs normal; last close ₹218.32, +17.2% from the pivot | no | vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
