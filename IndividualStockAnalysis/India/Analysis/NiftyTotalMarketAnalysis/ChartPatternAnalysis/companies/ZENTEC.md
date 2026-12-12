# ZENTEC — Zen Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹2,010.00 is 6.0% above the last close ₹1,896.20.** Does not qualify — fails vs market, rs outperform.

![weekly chart with the general market](../charts/ZENTEC.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +36.2%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-03-30 (11.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.63x the average day of the 10 weeks before them — heavier — week by week 1.00x → 2.47x → 0.77x (mixed), while the price went +12.8%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (399,746 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 398,947 | 1.00x | +6.7% |
| 2026-12-04 | 5 | 988,833 | 2.47x | +7.9% |
| 2026-12-08 (in progress) | 2 | 306,290 | 0.77x | -2.0% |
| **The 3 weeks** | 11 | 650,230 | **1.63x** | **+12.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,896.20 | ₹2,043.70 | ₹1,223.00 | 7.2% | ₹1,703.53 | ₹1,741.82 | 471,992 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,043.70 | 2026-08-19 | ₹2,043.70 |
| cup low −28% ₹1,463.00 | 2026-10-23 | ₹1,463.00 |
| Pivot | 2026-12-02 | ₹2,010.00 |
| Last close | 2026-12-08 | ₹1,896.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 67.1% from ₹1,223.00 (2026-01-14) to ₹2,043.70 (2026-08-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 10.3%, 5.4%, 5.8%, 7.9%, 11.2%, 4.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 44.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.4% from the left peak ₹2,043.70 (2026-08-19) to the low ₹1,463.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.4% against the Nifty 500's 9.2% over the same weeks: 3.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 12 weekly closes (41.7%) in its lower third (≤ ₹1,656.57) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.6 months, 2026-08-19 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-02 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,878.70 on 2026-12-08, 1.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 121.9% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,878.70 against the base's midpoint ₹1,753.35 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,878.70 against the 10-week average ₹1,703.53 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.5% from the pivot ₹2,010.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,010.00 is 1.6% below the left peak ₹2,043.70 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 28.4% down from the top, 2.1 months from the start (2026-08-19) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.2 weeks, 2026-08-19 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 98 (first third = 100); -4.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.8% over 6 weeks (2026-06-19 → 2026-07-31) and has improved for 19 weeks since; still 9.5% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +8.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-19 | Second base forming for 118 sessions; pivot ₹2,043.70 is 7.8% above the last close ₹1,896.20 | no | clear uptrend, short advance, on top, rs in base, rs outperform |
| Flat base | 2026-11-02 | Breakout on 2026-12-01 over the pivot ₹1,829.90 on volume +305.1% vs normal; last close ₹1,896.20, +3.6% from the pivot | no | clear uptrend, flat length |
| Base on top of base | 2026-04-21 | Breakout on 2026-06-17 over the pivot ₹1,885.00 on volume +56.9% vs normal; last close ₹1,896.20, +0.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, market new lows |
| Cup with handle | 2026-04-21 | Breakout on 2026-05-27 over the pivot ₹1,676.00 on volume +162.7% vs normal; last close ₹1,896.20, +13.1% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, consolidation, rs recovery |
| Double bottom | 2026-04-21 | Breakout on 2026-05-27 over the pivot ₹1,676.00 on volume +162.7% vs normal; last close ₹1,896.20, +13.1% from the pivot | no | clear uptrend, vs market, base length, consolidation, rs recovery |
| Saucer with handle | 2025-09-19 | Breakout on 2026-04-17 over the pivot ₹1,582.00 on volume +130.7% vs normal; last close ₹1,896.20, +19.9% from the pivot | no | clear uptrend, saucer shallow, vs market, shakeout, rs recovery |
| Double bottom | 2026-03-11 | Breakout on 2026-04-09 over the pivot ₹1,464.00 on volume +445.4% vs normal; last close ₹1,896.20, +29.5% from the pivot | no | clear uptrend, base length, second bottom, consolidation, rs recovery |
| Flat base | 2025-11-17 | Breakout on 2026-04-09 over the pivot ₹1,479.40 on volume +445.4% vs normal; last close ₹1,896.20, +28.2% from the pivot | no | clear uptrend, flat depth, rs recovery |
| Base on top of base | 2025-12-22 | Breakout on 2026-04-09 over the pivot ₹1,473.00 on volume +445.4% vs normal; last close ₹1,896.20, +28.7% from the pivot | no | clear uptrend, on top, rs recovery |
| Double bottom | 2025-11-17 | Breakout on 2025-12-22 over the pivot ₹1,394.00 on volume +16.5% vs normal; last close ₹1,896.20, +36.0% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, upper half, above 10wk, breakout volume, rs in base, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
