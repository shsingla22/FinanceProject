# HINDALCO — Hindalco Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 21 sessions; pivot ₹971.65 is 5.1% above the last close ₹924.70.** Does not qualify — fails rounded, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/HINDALCO.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +14.6%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1997-01-08 (29.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.53x the average day of the 10 weeks before them — heavier — week by week 2.01x → 1.36x → 1.02x (falling), while the price went -0.5%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,365,907 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 10,766,015 | 2.01x | -0.7% |
| 2026-12-04 | 5 | 7,275,926 | 1.36x | -1.7% |
| 2026-12-08 (in progress) | 2 | 5,471,964 | 1.02x | +1.9% |
| **The 3 weeks** | 11 | 8,217,056 | **1.53x** | **-0.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹924.70 | ₹1,176.00 | ₹800.95 | 21.4% | ₹914.42 | ₹976.60 | 6,168,000 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,087.95 | 2026-08-12 | ₹1,087.95 |
| cup low −22% ₹851.10 | 2026-10-26 | ₹851.10 |
| Pivot | 2026-11-08 | ₹971.65 |
| Last close | 2026-12-08 | ₹924.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.5% under the year's high ₹1,176.00 (2026-05-29); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 65.5% from ₹657.50 (2025-08-12) to ₹1,087.95 (2026-08-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 9.1%, 5.5%, 7.5%, 6.0%, 3.2%, 2.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 85.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 3 such down week(s) (2026-11-13, 2026-11-20, 2026-11-27) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.8% from the left peak ₹1,087.95 (2026-08-12) to the low ₹851.10 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.8% against the Nifty 500's 9.5% over the same weeks: 2.3x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 13 weekly closes (30.8%) in its lower third (≤ ₹930.05) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.9 months, 2026-08-12 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹879.30 on 2026-11-25, 4.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 134.5% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹879.30 against the base's midpoint ₹969.53 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹879.30 against the 10-week average ₹919.77 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.5% from the pivot ₹971.65 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹971.65 is 10.7% below the left peak ₹1,087.95 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.8% down from the top, 2.5 months from the start (2026-08-12) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.2 weeks, 2026-08-12 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-13); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 89 (first third = 100); -12.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.2% over 27 weeks (2026-05-29 → 2026-12-04) and has improved for 1 weeks since; still 23.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -13.0%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-29 | Right side of the W forming for 133 sessions; pivot ₹1,087.95 is 17.7% above the last close ₹924.70 | no | vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-08 | Flat base forming for 21 sessions; pivot ₹971.65 is 5.1% above the last close ₹924.70 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-08-12 | Second base forming for 81 sessions; pivot ₹1,087.95 is 17.7% above the last close ₹924.70 | no | clear uptrend, on top, rs in base, rs recovery, rs outperform |
| Flat base | 2026-07-14 | Breakout on 2026-08-04 over the pivot ₹998.00 on volume +34.8% vs normal; last close ₹924.70, -7.3% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-04-28 | Breakout on 2026-05-14 over the pivot ₹1,082.40 on volume -23.9% vs normal; last close ₹924.70, -14.6% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume, consolidation |
| Flat base | 2026-01-29 | Breakout on 2026-04-16 over the pivot ₹1,038.00 on volume +53.2% vs normal; last close ₹924.70, -10.9% from the pivot | no | flat depth, three bottoms |
| Base on top of base | 2026-03-05 | Breakout on 2026-04-09 over the pivot ₹983.50 on volume +35.5% vs normal; last close ₹924.70, -6.0% from the pivot | no | on top, breakout volume, consolidation |
| Double bottom | 2026-01-29 | Breakout on 2026-03-05 over the pivot ₹946.90 on volume +161.4% vs normal; last close ₹924.70, -2.3% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, consolidation |
| Base on top of base | 2026-01-06 | Breakout on 2026-01-28 over the pivot ₹985.00 on volume +141.0% vs normal; last close ₹924.70, -6.1% from the pivot | no | second length, consolidation |
| Flat base | 2025-10-30 | Breakout on 2025-12-22 over the pivot ₹864.40 on volume -16.8% vs normal; last close ₹924.70, +7.0% from the pivot | no | breakout volume |
| Ascending base | 2025-01-21 | Breakout on 2025-12-22 over the pivot ₹864.00 on volume -16.8% vs normal; last close ₹924.70, +7.0% from the pivot | no | clear uptrend, prior uptrend, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
