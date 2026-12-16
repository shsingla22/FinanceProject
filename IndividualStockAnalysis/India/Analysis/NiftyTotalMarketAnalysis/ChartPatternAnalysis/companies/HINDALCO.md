# HINDALCO — Hindalco Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 26 sessions; pivot ₹971.65 is 5.2% above the last close ₹923.95.** Does not qualify — fails rounded, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/HINDALCO.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +13.7%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1997-01-08 (29.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.03x the average day of the 10 weeks before them — about the same — week by week 1.23x → 0.84x → 0.98x (mixed), while the price went +0.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,914,805 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 7,275,926 | 1.23x | -1.7% |
| 2026-12-11 | 5 | 4,970,166 | 0.84x | -0.2% |
| 2026-12-15 (in progress) | 2 | 5,787,238 | 0.98x | +2.0% |
| **The 3 weeks** | 12 | 6,067,078 | **1.03x** | **+0.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹923.95 | ₹1,176.00 | ₹803.10 | 21.4% | ₹914.86 | ₹969.78 | 6,242,875 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,087.95 | 2026-08-12 | ₹1,087.95 |
| cup low −22% ₹851.10 | 2026-10-26 | ₹851.10 |
| Pivot | 2026-11-08 | ₹971.65 |
| Last close | 2026-12-15 | ₹923.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.5% under the year's high ₹1,176.00 (2026-05-29); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 65.5% from ₹657.50 (2025-08-12) to ₹1,087.95 (2026-08-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 5.5%, 7.5%, 6.0%, 3.2%, 5.2%, 2.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 85.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 3 such down week(s) (2026-11-13, 2026-11-20, 2026-11-27) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.8% from the left peak ₹1,087.95 (2026-08-12) to the low ₹851.10 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.8% against the Nifty 500's 9.5% over the same weeks: 2.3x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 13 weekly closes (30.8%) in its lower third (≤ ₹930.05) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-12 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 26 sessions (5.2 weeks) from 2026-11-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹879.30 on 2026-11-25, 4.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 121.0% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹879.30 against the base's midpoint ₹969.53 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹879.30 against the 10-week average ₹919.77 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.5% from the pivot ₹971.65 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹971.65 is 10.7% below the left peak ₹1,087.95 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.8% down from the top, 2.5 months from the start (2026-08-12) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.2 weeks, 2026-08-12 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-13); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 88 (first third = 100); -12.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.8% over 28 weeks (2026-05-29 → 2026-12-11) and has improved for 1 weeks since; still 23.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -8.9%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-29 | Right side of the W forming for 138 sessions; pivot ₹1,087.95 is 17.7% above the last close ₹923.95 | no | vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-08 | Flat base forming for 26 sessions; pivot ₹971.65 is 5.2% above the last close ₹923.95 | no | clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-08-12 | Second base forming for 86 sessions; pivot ₹1,087.95 is 17.7% above the last close ₹923.95 | no | clear uptrend, on top, rs in base, rs recovery, rs outperform |
| Flat base | 2026-07-14 | Breakout on 2026-08-04 over the pivot ₹998.00 on volume +34.8% vs normal; last close ₹923.95, -7.4% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-04-28 | Breakout on 2026-05-14 over the pivot ₹1,082.40 on volume -23.9% vs normal; last close ₹923.95, -14.6% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume, consolidation |
| Flat base | 2026-01-29 | Breakout on 2026-04-16 over the pivot ₹1,038.00 on volume +53.2% vs normal; last close ₹923.95, -11.0% from the pivot | no | flat depth, three bottoms |
| Base on top of base | 2026-03-05 | Breakout on 2026-04-09 over the pivot ₹983.50 on volume +35.5% vs normal; last close ₹923.95, -6.1% from the pivot | no | on top, breakout volume, consolidation |
| Double bottom | 2026-01-29 | Breakout on 2026-03-05 over the pivot ₹946.90 on volume +161.4% vs normal; last close ₹923.95, -2.4% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, consolidation |
| Base on top of base | 2026-01-06 | Breakout on 2026-01-28 over the pivot ₹985.00 on volume +141.0% vs normal; last close ₹923.95, -6.2% from the pivot | no | second length, consolidation |
| Flat base | 2025-10-30 | Breakout on 2025-12-22 over the pivot ₹864.40 on volume -16.8% vs normal; last close ₹923.95, +6.9% from the pivot | no | breakout volume |
| Ascending base | 2025-01-21 | Breakout on 2025-12-22 over the pivot ₹864.00 on volume -16.8% vs normal; last close ₹923.95, +6.9% from the pivot | no | clear uptrend, prior uptrend, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
