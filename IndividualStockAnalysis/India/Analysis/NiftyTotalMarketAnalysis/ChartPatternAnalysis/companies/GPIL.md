# GPIL — Godawari Power & Ispat Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹235.05 is 11.3% above the last close ₹211.26.** Does not qualify — fails clear uptrend, vs market, rounded, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GPIL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -8.4%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-04-25 (20.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.64x the average day of the 10 weeks before them — lighter — week by week 0.67x → 0.71x → 0.39x (mixed), while the price went +0.1%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,361,913 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 916,307 | 0.67x | +2.6% |
| 2026-12-11 | 5 | 969,156 | 0.71x | -1.6% |
| 2026-12-15 (in progress) | 2 | 532,894 | 0.39x | -0.9% |
| **The 3 weeks** | 12 | 874,425 | **0.64x** | **+0.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹211.26 | ₹320.00 | ₹189.15 | 34.0% | ₹210.86 | ₹235.18 | 1,243,139 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹256.00 | 2026-08-18 | ₹256.00 |
| cup low −26% ₹189.15 | 2026-10-23 | ₹189.15 |
| Pivot | 2026-11-19 | ₹235.05 |
| Last close | 2026-12-15 | ₹211.26 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.0% under the year's high ₹320.00 (2026-05-20) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 37.6% from ₹186.00 (2025-08-11) to ₹256.00 (2026-08-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 12.1%, 8.0%, 6.4%, 5.2%, 2.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 50.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.1% from the left peak ₹256.00 (2026-08-18) to the low ₹189.15 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.1% against the Nifty 500's 9.2% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 14 weekly closes (21.4%) in its lower third (≤ ₹211.43) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.9 months, 2026-08-18 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹205.60 on 2026-12-02, 4.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 45.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹205.60 against the base's midpoint ₹222.57 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹205.60 against the 10-week average ₹209.61 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.5% from the pivot ₹235.05 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹235.05 is 8.2% below the left peak ₹256.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.1% down from the top, 2.2 months from the start (2026-08-18) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.4 weeks, 2026-08-18 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 87 (first third = 100); -16.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.7% over 35 weeks (2026-04-17 → 2026-12-15) and has improved for 0 weeks since; still 34.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -25.0%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-19 | Right side of the W forming for 18 sessions; pivot ₹222.00 is 5.1% above the last close ₹211.26 | no | clear uptrend, prior uptrend, depth, vs market, base length, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-11-19 | Second base forming for 18 sessions; pivot ₹235.05 is 11.3% above the last close ₹211.26 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-09-09 | Breakout on 2026-11-19 over the pivot ₹225.00 on volume +281.6% vs normal; last close ₹211.26, -6.1% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, rs recovery, rs outperform |
| Flat base | 2026-01-05 | Breakout on 2026-04-07 over the pivot ₹284.55 on volume +138.7% vs normal; last close ₹211.26, -25.8% from the pivot — since fallen below the base's last low | no | flat depth |
| Cup with handle | 2026-02-18 | Breakout on 2026-03-25 over the pivot ₹268.00 on volume +206.7% vs normal; last close ₹211.26, -21.2% from the pivot — since fallen below the base's last low | no | rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-01-05 | Breakout on 2026-03-25 over the pivot ₹268.00 on volume +206.7% vs normal; last close ₹211.26, -21.2% from the pivot — since fallen below the base's last low | no | vs market, base length, shakeout, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
