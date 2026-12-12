# DEVYANI — Devyani International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 22 sessions; pivot ₹133.44 is 4.0% above the last close ₹128.29.** Does not qualify — fails clear uptrend, vs market, base length, upper half, above 10wk, rs in base, rs recovery.

![weekly chart with the general market](../charts/DEVYANI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -6.2%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-08-16 (5.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹91.55 on 2026-04-02, with the Nifty 500 in a correction, and is +40.1% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.28x the average day of the 10 weeks before them — heavier — week by week 1.63x → 0.87x → 1.40x (mixed), while the price went +5.4%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,618,077 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,643,176 | 1.63x | +3.5% |
| 2026-12-04 | 5 | 1,413,831 | 0.87x | -0.3% |
| 2026-12-11 | 5 | 2,259,671 | 1.40x | +2.1% |
| **The 3 weeks** | 14 | 2,067,158 | **1.28x** | **+5.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹128.29 | ₹159.66 | ₹91.55 | 19.7% | ₹124.19 | ₹124.40 | 1,623,460 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹145.40 | 2026-09-22 | ₹145.40 |
| cup low −22% ₹113.29 | 2026-10-22 | ₹113.29 |
| Pivot | 2026-11-11 | ₹133.44 |
| Last close | 2026-12-11 | ₹128.29 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 22.2% under the year's high ₹186.95 (2025-09-15) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.8% from ₹91.55 (2026-04-02) to ₹145.40 (2026-09-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 13.0%, 5.9%, 7.3%, 6.6%, 8.2%, 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 47.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.1% from the left peak ₹145.40 (2026-09-22) to the low ₹113.29 (2026-10-22) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.1% against the Nifty 500's 5.8% over the same weeks: 3.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 7 weekly closes (57.1%) in its lower third (≤ ₹123.99) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.6 months, 2026-09-22 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹118.62 on 2026-11-25, 6.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 26.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹118.62 against the base's midpoint ₹129.34 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹118.62 against the 10-week average ₹124.98 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.1% from the pivot ₹133.44 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹133.44 is 8.2% below the left peak ₹145.40 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.1% down from the top, 1.0 months from the start (2026-09-22) to the low (2026-10-22) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.2 weeks, 2026-09-22 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 91 (first third = 100); -11.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.9% over 9 weeks (2026-09-18 → 2026-11-20) and has improved for 3 weeks since; still 14.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +20.5%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-11 | Handle forming for 8 sessions; pivot ₹131.79 is 2.7% above the last close ₹128.29 | no | clear uptrend, depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, rs recovery |
| Flat base | 2026-11-11 | Flat base forming for 22 sessions; pivot ₹133.44 is 4.0% above the last close ₹128.29 | no | clear uptrend, flat length, rs recovery |
| Base on top of base | 2026-08-25 | Second base forming for 75 sessions; pivot ₹155.95 is 21.6% above the last close ₹128.29 | no | clear uptrend, short advance, rs in base, rs recovery |
| Ascending base | 2026-03-25 | Breakout on 2026-08-07 over the pivot ₹129.97 on volume +563.7% vs normal; last close ₹128.29, -1.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks, rs recovery |
| Cup with handle | 2026-04-29 | Breakout on 2026-08-05 over the pivot ₹124.00 on volume +171.6% vs normal; last close ₹128.29, +3.5% from the pivot (another base of the same kind, from 2026-06-16, broke out the same day) | no | clear uptrend, vs market, rounded, upper half, above 10wk, rs in base, rs recovery |
| Double bottom | 2026-06-16 | Breakout on 2026-08-05 over the pivot ₹119.88 on volume +171.6% vs normal; last close ₹128.29, +7.0% from the pivot (another base of the same kind, from 2026-04-29, broke out the same day) | no | clear uptrend, depth, vs market, base length, rs recovery |
| Ascending base | 2026-06-16 | Breakout on 2026-08-05 over the pivot ₹124.00 on volume +171.6% vs normal; last close ₹128.29, +3.5% from the pivot | no | clear uptrend, three pullbacks, higher lows, market pullbacks, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
