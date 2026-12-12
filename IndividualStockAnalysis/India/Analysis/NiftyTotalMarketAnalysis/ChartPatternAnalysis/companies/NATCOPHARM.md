# NATCOPHARM — NATCO Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 19 sessions; pivot ₹881.80 is 9.0% above the last close ₹808.90.** Does not qualify — fails clear uptrend, prior uptrend, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/NATCOPHARM.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -13.4%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-12-27 (31.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.55x the average day of the 10 weeks before them — lighter — week by week 0.57x → 0.67x → 0.40x (mixed), while the price went -0.7%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (699,962 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 397,923 | 0.57x | -1.8% |
| 2026-12-04 | 5 | 468,313 | 0.67x | +1.4% |
| 2026-12-11 | 5 | 282,074 | 0.40x | -0.2% |
| **The 3 weeks** | 14 | 381,687 | **0.55x** | **-0.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹808.90 | ₹1,226.80 | ₹773.60 | 34.1% | ₹799.77 | ₹870.21 | 645,714 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹964.85 | 2026-08-14 | ₹964.85 |
| cup low −20% ₹773.60 | 2026-10-22 | ₹773.60 |
| Pivot | 2026-11-16 | ₹881.80 |
| Last close | 2026-12-11 | ₹808.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.4% under the year's high ₹1,226.80 (2026-05-12) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 22.3% from ₹789.00 (2025-09-30) to ₹964.85 (2026-08-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 4 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 9.8%, 2.9%, 3.3%, 3.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 62.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.8% from the left peak ₹964.85 (2026-08-14) to the low ₹773.60 (2026-10-22) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.8% against the Nifty 500's 8.5% over the same weeks: 2.3x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 11 of the cup's 15 weekly closes (73.3%) in its lower third (≤ ₹837.35) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.9 months, 2026-08-14 to 2026-12-11 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹794.50 on 2026-11-30, 1.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 50.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹794.50 against the base's midpoint ₹869.23 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹794.50 against the 10-week average ₹800.49 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.9% from the pivot ₹881.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹881.80 is 8.6% below the left peak ₹964.85 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.8% down from the top, 2.3 months from the start (2026-08-14) to the low (2026-10-22) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.4 weeks, 2026-08-14 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 93 (first third = 100); -12.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 37.3% over 30 weeks (2026-05-15 → 2026-12-11) and has improved for 0 weeks since; still 37.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -4.0%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-14 | Right side of the W forming for 82 sessions; pivot ₹881.80 is 9.0% above the last close ₹808.90 | no | clear uptrend, prior uptrend, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-16 | Flat base forming for 19 sessions; pivot ₹881.80 is 9.0% above the last close ₹808.90 | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-04-08 | Breakout on 2026-05-06 over the pivot ₹1,134.85 on volume -10.3% vs normal; last close ₹808.90, -28.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-03-10 | Breakout on 2026-04-07 over the pivot ₹1,053.00 on volume +85.6% vs normal; last close ₹808.90, -23.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, consolidation |
| Saucer with handle | 2025-07-24 | Breakout on 2026-02-25 over the pivot ₹960.40 on volume +328.3% vs normal; last close ₹808.90, -15.8% from the pivot | no | clear uptrend, saucer shallow, vs market, handle length, upper half, above 10wk, no wedge, handle drop, rs recovery |
| Base on top of base | 2025-12-04 | Breakout on 2026-02-25 over the pivot ₹960.40 on volume +328.3% vs normal; last close ₹808.90, -15.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, rs recovery |
| Cup with handle | 2026-01-07 | Breakout on 2026-02-24 over the pivot ₹932.00 on volume +837.8% vs normal; last close ₹808.90, -13.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, consolidation, rs recovery, rs outperform |
| Double bottom | 2025-07-24 | Breakout on 2026-02-24 over the pivot ₹932.00 on volume +837.8% vs normal; last close ₹808.90, -13.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Double bottom | 2026-01-07 | Breakout on 2026-02-16 over the pivot ₹880.50 on volume +2900.1% vs normal; last close ₹808.90, -8.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk, no wedge, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
