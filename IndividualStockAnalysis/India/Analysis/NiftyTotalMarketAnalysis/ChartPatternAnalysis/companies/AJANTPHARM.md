# AJANTPHARM — Ajanta Pharmaceuticals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 30 sessions; pivot ₹3,619.90 is 9.5% above the last close ₹3,306.10.** Does not qualify — fails rounded, upper half, above 10wk, rs recovery, rs outperform.

![weekly chart with the general market](../charts/AJANTPHARM.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +25.2%, Nifty 500 +1.6%, Nifty Midcap 150 +2.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-05-29 (26.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.75x the average day of the 10 weeks before them — lighter — week by week 0.53x → 0.52x → 1.15x (mixed), while the price went -0.3%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (149,341 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 78,676 | 0.53x | +1.3% |
| 2026-12-04 | 5 | 77,288 | 0.52x | -1.6% |
| 2026-12-11 | 5 | 171,386 | 1.15x | +0.0% |
| **The 3 weeks** | 14 | 111,291 | **0.75x** | **-0.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,306.10 | ₹3,796.00 | ₹2,545.80 | 12.9% | ₹3,344.41 | ₹3,360.40 | 150,075 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹3,796.00 | 2026-08-18 | ₹3,796.00 |
| cup low −16% ₹3,199.90 | 2026-10-22 | ₹3,199.90 |
| Pivot | 2026-10-30 | ₹3,619.90 |
| Last close | 2026-12-11 | ₹3,306.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.9% from ₹2,329.90 (2025-09-30) to ₹3,796.00 (2026-08-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 6.8%, 4.4%, 4.9%, 4.6%, 4.1%, 4.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 62.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 1 such down week(s) (2026-11-08) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.7% from the left peak ₹3,796.00 (2026-08-18) to the low ₹3,199.90 (2026-10-22) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.7% against the Nifty 500's 8.5% over the same weeks: 1.9x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 11 weekly closes (18.2%) in its lower third (≤ ₹3,398.60) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.8 months, 2026-08-18 to 2026-12-11 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 30 sessions (6.0 weeks) from 2026-10-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹3,214.40 on 2026-12-09, 2.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 70.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹3,214.40 against the base's midpoint ₹3,497.95 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹3,214.40 against the 10-week average ₹3,340.34 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.2% from the pivot ₹3,619.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,619.90 is 4.6% below the left peak ₹3,796.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.7% down from the top, 2.1 months from the start (2026-08-18) to the low (2026-10-22) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.0 weeks, 2026-08-18 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-08); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 90 (first third = 100); -11.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.7% over 10 weeks (2026-10-01 → 2026-12-11) and has improved for 0 weeks since; still 16.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +5.2%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -14.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-18 | Right side of the W forming for 80 sessions; pivot ₹3,619.90 is 9.5% above the last close ₹3,306.10 | no | second bottom, rs recovery, rs outperform |
| Double bottom | 2026-10-30 | Right side of the W forming for 30 sessions; pivot ₹3,428.80 is 3.7% above the last close ₹3,306.10 | no | depth, vs market, base length, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-08-17 | Second base forming for 81 sessions; pivot ₹3,796.00 is 14.8% above the last close ₹3,306.10 (the same base also meets the flat base rules) | no | on top, rs recovery, rs outperform |
| Flat base | 2026-07-21 | Breakout on 2026-08-13 over the pivot ₹3,598.80 on volume +6.6% vs normal; last close ₹3,306.10, -8.1% from the pivot | no | flat length, breakout volume, consolidation |
| Base on top of base | 2026-06-29 | Breakout on 2026-07-21 over the pivot ₹3,506.90 on volume +52.9% vs normal; last close ₹3,306.10, -5.7% from the pivot | no | second length, market new lows, consolidation |
| Cup with handle | 2026-03-13 | Breakout on 2026-06-29 over the pivot ₹3,314.90 on volume +602.6% vs normal; last close ₹3,306.10, -0.3% from the pivot | no | vs market, upper half, above 10wk, no wedge, handle drop |
| Base on top of base | 2026-05-14 | Breakout on 2026-06-29 over the pivot ₹3,314.90 on volume +602.6% vs normal; last close ₹3,306.10, -0.3% from the pivot (the same base also meets the flat base rules) | no | on top, market new lows, rs in base |
| Cup with handle | 2026-05-19 | Breakout on 2026-06-22 over the pivot ₹3,178.90 on volume +7.0% vs normal; last close ₹3,306.10, +4.0% from the pivot | no | vs market, rounded, base length, shakeout, upper half, breakout volume |
| Ascending base | 2025-08-19 | Breakout on 2026-05-14 over the pivot ₹3,228.00 on volume +156.6% vs normal; last close ₹3,306.10, +2.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market pullbacks |
| Base on top of base | 2026-02-25 | Breakout on 2026-03-12 over the pivot ₹3,081.60 on volume +122.0% vs normal; last close ₹3,306.10, +7.3% from the pivot | no | prior uptrend, second length, consolidation |
| Base on top of base | 2026-01-01 | Breakout on 2026-02-25 over the pivot ₹3,020.80 on volume +31.6% vs normal; last close ₹3,306.10, +9.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, breakout volume |
| Double bottom | 2025-03-21 | Breakout on 2026-01-01 over the pivot ₹2,875.20 on volume +497.8% vs normal; last close ₹3,306.10, +15.0% from the pivot | no | clear uptrend, vs market, base length, rs in base, rs recovery |
| Base on top of base | 2025-12-04 | Breakout on 2025-12-22 over the pivot ₹2,690.00 on volume +72.1% vs normal; last close ₹3,306.10, +22.9% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
