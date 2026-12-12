# PINELABS — Pine Labs Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹178.28 is 7.5% above the last close ₹165.90.** Does not qualify — fails clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk, rs recovery.

![weekly chart with the general market](../charts/PINELABS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -33.0%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-11-14 (1.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.26x the average day of the 10 weeks before them — lighter — week by week 0.21x → 0.38x → 0.19x (mixed), while the price went +3.8%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (25,713,238 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 5,274,710 | 0.21x | +2.7% |
| 2026-12-04 | 5 | 9,861,085 | 0.38x | +6.1% |
| 2026-12-11 | 5 | 4,891,737 | 0.19x | -4.7% |
| **The 3 weeks** | 14 | 6,775,925 | **0.26x** | **+3.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹165.90 | ₹251.80 | ₹134.73 | 34.1% | ₹163.99 | ₹160.66 | 14,020,327 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹178.58 | 2026-11-13 | ₹178.58 |
| cup low −11% ₹158.82 | 2026-11-19 | ₹158.82 |
| Pivot | 2026-12-07 | ₹178.28 |
| Last close | 2026-12-11 | ₹165.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 37.1% under the year's high ₹284.00 (2025-11-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.5% from ₹134.73 (2026-05-27) to ₹178.58 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 6.2%; the stock's usual weekly range 10.3%); ranges 5.5%, 9.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 47.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.1% from the left peak ₹178.58 (2026-11-13) to the low ₹158.82 (2026-11-19) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.1% against the Nifty 500's 0.8% over the same weeks: 13.7x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹165.41) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-13 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-07 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹163.35 on 2026-12-11, 2.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 26.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹163.35 against the base's midpoint ₹168.70 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹163.35 against the 10-week average ₹163.99 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.4% from the pivot ₹178.28 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹178.28 is 0.2% below the left peak ₹178.58 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.1% down from the top, 0.2 months from the start (2026-11-13) to the low (2026-11-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-13 to 2026-12-11 — a square box (4–7 weeks, 11.1% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13, 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 97 (first third = 100); -7.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 44.0% over 27 weeks (2026-01-23 → 2026-07-31) and has improved for 19 weeks since; still 35.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +14.3%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-13 | Right side of the W forming for 20 sessions; pivot ₹178.28 is 7.5% above the last close ₹165.90 | no | clear uptrend, depth, vs market, base length, second bottom, rs recovery |
| Base on top of base | 2026-09-11 | Second base forming for 62 sessions; pivot ₹206.38 is 24.4% above the last close ₹165.90 | no | clear uptrend, prior uptrend, on top, rs in base, rs recovery |
| Ascending base | 2026-10-15 | Ascending base forming for 40 sessions; pivot ₹178.58 is 7.6% above the last close ₹165.90 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market pullbacks, rs in base, rs recovery |
| Base on top of base | 2026-08-11 | Breakout on 2026-09-09 over the pivot ₹173.94 on volume +103.7% vs normal; last close ₹165.90, -4.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |
| Double bottom | 2026-06-25 | Breakout on 2026-08-11 over the pivot ₹163.99 on volume +95.9% vs normal; last close ₹165.90, +1.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, consolidation, rs recovery, rs outperform |
| Flat base | 2026-06-25 | Breakout on 2026-08-11 over the pivot ₹164.40 on volume +95.9% vs normal; last close ₹165.90, +0.9% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
