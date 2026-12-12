# OLECTRA — Olectra Greentech Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹1,046.00 is 3.6% above the last close ₹1,009.45.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, base length, shakeout, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/OLECTRA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -17.1%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2002-03-20 (24.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.92x the average day of the 10 weeks before them — about the same — week by week 0.79x → 0.68x → 1.26x (mixed), while the price went +1.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (400,927 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 316,742 | 0.79x | +2.2% |
| 2026-12-04 | 5 | 272,940 | 0.68x | -3.2% |
| 2026-12-11 | 5 | 507,160 | 1.26x | +2.3% |
| **The 3 weeks** | 14 | 369,105 | **0.92x** | **+1.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,009.45 | ₹1,556.00 | ₹866.60 | 35.1% | ₹1,011.54 | ₹1,209.92 | 374,528 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,098.60 | 2026-11-09 | ₹1,098.60 |
| cup low −12% ₹970.15 | 2026-11-25 | ₹970.15 |
| Pivot | 2026-12-07 | ₹1,046.00 |
| Last close | 2026-12-11 | ₹1,009.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.5% under the year's high ₹1,557.90 (2025-11-03) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.8% from ₹866.60 (2026-03-16) to ₹1,098.60 (2026-11-09) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 6.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 66.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.7% from the left peak ₹1,098.60 (2026-11-09) to the low ₹970.15 (2026-11-25) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.7% against the Nifty 500's 1.4% over the same weeks: 8.3x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 5 weekly closes (60.0%) in its lower third (≤ ₹1,012.97) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-11-09 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-07 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹991.00 on 2026-12-10, -0.9% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 65.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹991.00 against the base's midpoint ₹1,034.38 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹991.00 against the 10-week average ₹1,010.70 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.3% from the pivot ₹1,046.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,046.00 is 4.8% below the left peak ₹1,098.60 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.7% down from the top, 0.5 months from the start (2026-11-09) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-09 to 2026-12-11 — a square box (4–7 weeks, 11.7% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 98 (first third = 100); -3.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 37.6% over 24 weeks (2026-06-19 → 2026-12-04) and has improved for 1 weeks since; still 36.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -19.4%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-09 | Flat base forming for 23 sessions; pivot ₹1,098.60 is 8.8% above the last close ₹1,009.45 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-18 over the pivot ₹1,393.00 on volume +255.6% vs normal; last close ₹1,009.45, -27.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, consolidation, rs recovery |
| Saucer with handle | 2025-10-31 | Breakout on 2026-06-18 over the pivot ₹1,397.90 on volume +255.6% vs normal; last close ₹1,009.45, -27.8% from the pivot — since fallen below the base's last low | no | saucer shallow, rounded, vs market, upper half, above 10wk, no wedge, handle drop, rs recovery |
| Ascending base | 2026-03-10 | Breakout on 2026-06-18 over the pivot ₹1,397.90 on volume +255.6% vs normal; last close ₹1,009.45, -27.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
